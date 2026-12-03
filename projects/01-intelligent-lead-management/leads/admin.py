from django.contrib import admin

from .models import NotificationLog, Prospect, Relance


@admin.register(Prospect)
class ProspectAdmin(admin.ModelAdmin):
    list_display = ["nom", "entreprise", "score", "priorite", "statut", "created_at"]
    list_filter = ["priorite", "statut", "source", "created_at"]
    search_fields = ["nom", "email", "entreprise", "besoin"]
    readonly_fields = ["score", "priorite", "resume_ia", "prochaine_action", "created_at", "updated_at"]


@admin.register(Relance)
class RelanceAdmin(admin.ModelAdmin):
    list_display = ["prospect", "date_prevue", "canal", "statut"]
    list_filter = ["statut", "canal"]


@admin.register(NotificationLog)
class NotificationLogAdmin(admin.ModelAdmin):
    list_display = ["prospect", "canal", "destinataire", "statut", "created_at"]
    list_filter = ["canal", "statut"]
    readonly_fields = ["created_at"]
