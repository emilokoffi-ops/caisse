from django.urls import path
from . import views

app_name = 'gestion'

urlpatterns = [
    # Tableau de bord
    path('', views.tableau_bord, name='tableau_bord'),
    
    # Adhérents
    path('adherents/', views.adherent_list, name='adherent_list'),
    path('adherent/<int:pk>/', views.adherent_detail, name='adherent_detail'),
    path('adherent/ajouter/', views.adherent_create, name='adherent_create'),
    path('adherent/<int:pk>/modifier/', views.adherent_update, name='adherent_update'),
    
    # Cotisations
    path('cotisations/', views.liste_cotisations, name='liste_cotisations'),
    path('cotisation/<int:pk>/', views.detail_cotisation, name='detail_cotisation'),
    path('cotisation/ajouter/', views.ajouter_cotisation, name='ajouter_cotisation'),
    path('cotisation/<int:pk>/modifier/', views.modifier_cotisation, name='modifier_cotisation'),
]