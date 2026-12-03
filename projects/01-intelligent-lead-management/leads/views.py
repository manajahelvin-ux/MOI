"""Vues — Intelligent Lead Management.

Parcours prospect : accueil (formulaire) → qualification (agent IA)
→ merci → CRM (dashboard, fiche, relances).
Intégration n8n : POST /webhook/prospect/ crée un prospect qualifié.
"""
import json

from django.conf import settings
from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt

from . import agent, notifications
from .forms import ProspectForm, QualificationForm, RelanceForm, StatutForm
from .models import Prospect, Relance


def home(request):
    form = ProspectForm()
    return render(request, "leads/home.html", {"form": form})


def qualify(request):
    """Wizard en 2 étapes avec analyse IA entre les deux."""
    etape = request.GET.get("etape", "1")
    if etape == "2" and request.method == "POST":
        form = QualificationForm(request.POST)
        if form.is_valid():
            prospect = form.save(commit=False)
            # Récupérer l'étape 1 depuis la session
            donnees_etape1 = request.session.get("prospect_etape1", {})
            for champ, valeur in donnees_etape1.items():
                setattr(prospect, champ, valeur)
            prospect.source = "conversationnel"
            prospect.commercial = getattr(settings, "COMMERCIAL_NOM", "Commercial")
            prospect.save()
            analyse = agent.analyser_prospect(prospect)
            prospect.save(update_fields=["score", "priorite", "resume_ia", "prochaine_action", "updated_at"])
            notifications.notifier_commercial(prospect)
            notifications.notifier_prospect_merci(prospect)
            request.session.pop("prospect_etape1", None)
            messages.success(request, f"Prospect qualifié (score {analyse['score']}/100, mode {analyse['mode']}).")
            return redirect("merci", pk=prospect.pk)
    elif request.method == "POST":
        form = ProspectForm(request.POST)
        if form.is_valid():
            request.session["prospect_etape1"] = form.cleaned_data
            return redirect(f"{request.path}?etape=2")
    else:
        form = ProspectForm()
    if etape == "2":
        return render(request, "leads/qualify.html", {"form": QualificationForm(), "etape": 2, "questions": agent.QUESTIONS_QUALIFICATION[1:]})
    return render(request, "leads/qualify.html", {"form": form, "etape": 1, "questions": agent.QUESTIONS_QUALIFICATION[:1]})


def merci(request, pk):
    prospect = get_object_or_404(Prospect, pk=pk)
    return render(request, "leads/merci.html", {"prospect": prospect})


def dashboard(request):
    prospects = Prospect.objects.all()
    statut_filtre = request.GET.get("statut", "")
    priorite_filtre = request.GET.get("priorite", "")
    if statut_filtre:
        prospects = prospects.filter(statut=statut_filtre)
    if priorite_filtre:
        prospects = prospects.filter(priorite=priorite_filtre)
    relances_a_venir = Relance.objects.filter(statut="a_faire", date_prevue__gte=timezone.now()).select_related("prospect")[:10]
    relances_retard = [r for r in Relance.objects.filter(statut="a_faire").select_related("prospect") if r.en_retard]
    stats = {
        "total": Prospect.objects.count(),
        "chauds": Prospect.objects.filter(priorite="chaud").count(),
        "nouveaux": Prospect.objects.filter(statut="nouveau").count(),
        "relances_retard": len(relances_retard),
    }
    return render(request, "leads/dashboard.html", {
        "prospects": prospects,
        "stats": stats,
        "relances_a_venir": relances_a_venir,
        "relances_retard": relances_retard,
        "statut_filtre": statut_filtre,
        "priorite_filtre": priorite_filtre,
        "statuts": Prospect.STATUT_CHOICES,
        "priorites": Prospect.PRIORITE_CHOICES,
    })


def prospect_detail(request, pk):
    prospect = get_object_or_404(Prospect, pk=pk)
    if request.method == "POST" and "relance" in request.POST:
        form_relance = RelanceForm(request.POST)
        if form_relance.is_valid():
            relance = form_relance.save(commit=False)
            relance.prospect = prospect
            relance.save()
            messages.success(request, "Relance planifiée.")
            return redirect("prospect_detail", pk=pk)
    elif request.method == "POST":
        form_statut = StatutForm(request.POST, instance=prospect)
        if form_statut.is_valid():
            form_statut.save()
            messages.success(request, "Fiche prospect mise à jour.")
            return redirect("prospect_detail", pk=pk)
    else:
        form_relance = RelanceForm()
        form_statut = StatutForm(instance=prospect)
    return render(request, "leads/prospect_detail.html", {
        "prospect": prospect,
        "form_relance": form_relance,
        "form_statut": form_statut,
        "relances": prospect.relances.all(),
        "notifications": prospect.notifications.all()[:10],
    })


def relances(request):
    toutes = Relance.objects.filter(statut="a_faire").select_related("prospect").order_by("date_prevue")
    return render(request, "leads/relances.html", {"relances": toutes})


def marquer_relance_faite(request, pk):
    relance = get_object_or_404(Relance, pk=pk)
    relance.statut = "faite"
    relance.save(update_fields=["statut"])
    messages.success(request, "Relance marquée comme faite.")
    return redirect("relances")


@csrf_exempt
def webhook_prospect(request):
    """Endpoint pour n8n → Django : crée un prospect qualifié depuis un webhook.

    POST JSON : {nom, email, telephone, entreprise, secteur, besoin, budget, delai, taille}
    En production : protéger par token partagé (header X-Webhook-Token) + HTTPS.
    """
    if request.method != "POST":
        return JsonResponse({"erreur": "Méthode non autorisée"}, status=405)
    try:
        donnees = json.loads(request.body.decode("utf-8") or "{}")
    except json.JSONDecodeError:
        return JsonResponse({"erreur": "JSON invalide"}, status=400)
    nom = str(donnees.get("nom", "")).strip()
    email = str(donnees.get("email", "")).strip()
    besoin = str(donnees.get("besoin", "")).strip()
    if not nom or not email or not besoin:
        return JsonResponse({"erreur": "Champs requis : nom, email, besoin"}, status=400)
    prospect = Prospect.objects.create(
        nom=nom, email=email, besoin=besoin,
        telephone=str(donnees.get("telephone", "")).strip(),
        entreprise=str(donnees.get("entreprise", "")).strip(),
        secteur=str(donnees.get("secteur", "")).strip(),
        budget=donnees.get("budget", "inconnu"),
        delai=donnees.get("delai", "inconnu"),
        taille=donnees.get("taille", "inconnu"),
        source="import",
        commercial=getattr(settings, "COMMERCIAL_NOM", "Commercial"),
    )
    analyse = agent.analyser_prospect(prospect)
    prospect.save(update_fields=["score", "priorite", "resume_ia", "prochaine_action", "updated_at"])
    notifications.notifier_commercial(prospect)
    return JsonResponse({
        "id": prospect.pk, "score": analyse["score"], "priorite": analyse["priorite"],
        "mode": analyse["mode"], "url_crm": f"/prospects/{prospect.pk}/",
    }, status=201)
