from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from django.utils import timezone
from django.db.models import Count, Max
import json
import cv2
import numpy as np
import face_recognition
import base64
from PIL import Image
import io
import os
import pickle

from .models import Personne, Presence
from .forms import PersonneForm

def home(request):
    """
    Page d'accueil avec la webcam pour la reconnaissance faciale
    """
    return render(request, 'face_recognition_app/home.html')

def dashboard(request):
    """
    Tableau de bord avec la liste des personnes et leurs présences
    """
    # Récupérer toutes les personnes avec leurs statistiques
    personnes = Personne.objects.annotate(
        nombre_presences=Count('presence'),
        derniere_presence=Max('presence__date_presence')
    ).order_by('nom', 'prenom')
    
    # Statistiques générales
    total_personnes = Personne.objects.count()
    total_presences_aujourd_hui = Presence.objects.filter(
        date_presence=timezone.now().date()
    ).count()
    
    context = {
        'personnes': personnes,
        'total_personnes': total_personnes,
        'total_presences_aujourd_hui': total_presences_aujourd_hui,
    }
    return render(request, 'face_recognition_app/dashboard.html', context)

def ajouter_personne(request):
    """
    Page pour ajouter une nouvelle personne
    """
    if request.method == 'POST':
        form = PersonneForm(request.POST, request.FILES)
        if form.is_valid():
            personne = form.save()
        messages.success(request, f'Personne {personne.prenom} {personne.nom} ajoutée avec succès!')
        return redirect('face_recognition_app:dashboard')
    else:
        form = PersonneForm()
    
    return render(request, 'face_recognition_app/ajouter_personne.html', {'form': form})

def detail_personne(request, personne_id):
    """
    Page de détail d'une personne avec son historique de présences
    """
    personne = get_object_or_404(Personne, id=personne_id)
    presences = Presence.objects.filter(personne=personne).order_by('-date_presence', '-heure_presence')
    
    context = {
        'personne': personne,
        'presences': presences,
    }
    return render(request, 'face_recognition_app/detail_personne.html', context)

@csrf_exempt
def detect_face(request):
    """
    API endpoint pour la détection et reconnaissance faciale
    """
    if request.method == 'POST':
        try:
            # Récupérer l'image depuis la requête
            data = json.loads(request.body)
            image_data = data.get('image')
            
            if not image_data:
                return JsonResponse({'error': 'Aucune image fournie'}, status=400)
            
            # Décoder l'image base64
            image_data = image_data.split(',')[1]  # Enlever le préfixe data:image/jpeg;base64,
            image_bytes = base64.b64decode(image_data)
            
            # Convertir en image PIL puis en array numpy
            image = Image.open(io.BytesIO(image_bytes))
            image_array = np.array(image)
            
            # Convertir RGB vers BGR pour OpenCV
            image_bgr = cv2.cvtColor(image_array, cv2.COLOR_RGB2BGR)
            
            # Détecter les visages
            face_locations = face_recognition.face_locations(image_array)
            
            if not face_locations:
                return JsonResponse({
                    'success': False,
                    'message': 'Aucun visage détecté'
                })
            
            # Encoder le premier visage détecté
            face_encoding = face_recognition.face_encodings(image_array, face_locations)[0]
            
            # Comparer avec les personnes enregistrées
            personnes = Personne.objects.all()
            meilleure_correspondance = None
            meilleure_distance = float('inf')
            
            for personne in personnes:
                encodage_connu = personne.get_encodage_numpy()
                if encodage_connu is not None:
                    distance = face_recognition.face_distance([encodage_connu], face_encoding)[0]
                    if distance < meilleure_distance:
                        meilleure_distance = distance
                        meilleure_correspondance = personne
            
            # Seuil de confiance (0.6 est une bonne valeur)
            seuil_confiance = 0.6
            
            if meilleure_correspondance and meilleure_distance < seuil_confiance:
                # Personne reconnue
                confiance = 1.0 - meilleure_distance
                presence, created = Presence.enregistrer_presence(meilleure_correspondance, confiance)
                
                return JsonResponse({
                    'success': True,
                    'recognized': True,
                    'personne': {
                        'id': meilleure_correspondance.id,
                        'nom': meilleure_correspondance.nom,
                        'prenom': meilleure_correspondance.prenom,
                        'confiance': round(confiance * 100, 2)
                    },
                    'presence_created': created,
                    'message': f'Bonjour {meilleure_correspondance.prenom} {meilleure_correspondance.nom}, vous êtes présent aujourd\'hui!'
                })
            else:
                # Nouvelle personne
                return JsonResponse({
                    'success': True,
                    'recognized': False,
                    'message': 'Nouvelle personne détectée. Veuillez vous enregistrer.',
                    'face_encoding': base64.b64encode(pickle.dumps(face_encoding)).decode('utf-8')
                })
                
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            }, status=500)
    
    return JsonResponse({'error': 'Méthode non autorisée'}, status=405)

@csrf_exempt
def enregistrer_nouvelle_personne(request):
    """
    API endpoint pour enregistrer une nouvelle personne
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            nom = data.get('nom')
            prenom = data.get('prenom')
            encodage_base64 = data.get('face_encoding')
            
            if not all([nom, prenom, encodage_base64]):
                return JsonResponse({'error': 'Données manquantes'}, status=400)
            
            # Créer la nouvelle personne
            personne = Personne.objects.create(
                nom=nom,
                prenom=prenom
            )
            
            # Décoder et sauvegarder l'encodage facial
            encodage_bytes = base64.b64decode(encodage_base64)
            encodage_numpy = pickle.loads(encodage_bytes)
            personne.set_encodage_numpy(encodage_numpy)
            personne.save()
            
            # Enregistrer la première présence
            Presence.enregistrer_presence(personne, 1.0)
            
            return JsonResponse({
                'success': True,
                'message': f'Personne {prenom} {nom} enregistrée avec succès!',
                'personne': {
                    'id': personne.id,
                    'nom': personne.nom,
                    'prenom': personne.prenom
                }
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            }, status=500)
    
    return JsonResponse({'error': 'Méthode non autorisée'}, status=405)

def statistiques(request):
    """
    Page de statistiques
    """
    # Statistiques des présences par jour (7 derniers jours)
    from datetime import timedelta
    
    dates = []
    presences_par_jour = []
    
    for i in range(7):
        date = timezone.now().date() - timedelta(days=i)
        count = Presence.objects.filter(date_presence=date).count()
        dates.append(date.strftime('%d/%m'))
        presences_par_jour.append(count)
    
    # Top 5 des personnes les plus présentes
    top_personnes = Personne.objects.annotate(
        nombre_presences=Count('presence')
    ).order_by('-nombre_presences')[:5]
    
    context = {
        'dates': list(reversed(dates)),
        'presences_par_jour': list(reversed(presences_par_jour)),
        'top_personnes': top_personnes,
    }
    
    return render(request, 'face_recognition_app/statistiques.html', context) 