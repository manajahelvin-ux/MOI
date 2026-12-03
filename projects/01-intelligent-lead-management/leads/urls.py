from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("qualification/", views.qualify, name="qualify"),
    path("merci/<int:pk>/", views.merci, name="merci"),
    path("crm/", views.dashboard, name="dashboard"),
    path("prospects/<int:pk>/", views.prospect_detail, name="prospect_detail"),
    path("relances/", views.relances, name="relances"),
    path("relances/<int:pk>/faite/", views.marquer_relance_faite, name="relance_faite"),
    path("webhook/prospect/", views.webhook_prospect, name="webhook_prospect"),
]
