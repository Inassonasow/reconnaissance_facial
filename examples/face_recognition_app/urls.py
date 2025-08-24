from django.urls import path
from . import views

app_name = 'face_recognition_app'

urlpatterns = [
    # Pages principales
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('ajouter/', views.ajouter_personne, name='ajouter_personne'),
    path('statistiques/', views.statistiques, name='statistiques'),
    path('personne/<int:personne_id>/', views.detail_personne, name='detail_personne'),
    
    # API endpoints
    path('api/detect-face/', views.detect_face, name='detect_face'),
    path('api/enregistrer-personne/', views.enregistrer_nouvelle_personne, name='enregistrer_nouvelle_personne'),
] 