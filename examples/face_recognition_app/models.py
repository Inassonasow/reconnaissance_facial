from django.db import models
from django.utils import timezone
import pickle
import base64
import numpy as np

class Personne(models.Model):
    """
    Modèle pour stocker les informations des personnes et leurs encodages faciaux
    """
    nom = models.CharField(max_length=100, verbose_name="Nom")
    prenom = models.CharField(max_length=100, verbose_name="Prénom")
    encodage_facial = models.TextField(verbose_name="Encodage facial")
    date_creation = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    photo = models.ImageField(upload_to='photos/', null=True, blank=True, verbose_name="Photo")
    
    class Meta:
        verbose_name = "Personne"
        verbose_name_plural = "Personnes"
        ordering = ['nom', 'prenom']
    
    def __str__(self):
        return f"{self.prenom} {self.nom}"
    
    def get_encodage_numpy(self):
        """
        Convertit l'encodage facial stocké en texte vers un array numpy
        """
        try:
            # Décoder l'encodage depuis base64
            encodage_bytes = base64.b64decode(self.encodage_facial)
            # Désérialiser avec pickle
            return pickle.loads(encodage_bytes)
        except Exception as e:
            print(f"Erreur lors de la conversion de l'encodage: {e}")
            return None
    
    def set_encodage_numpy(self, encodage_numpy):
        """
        Convertit un array numpy en texte pour stockage
        """
        try:
            # Sérialiser avec pickle
            encodage_bytes = pickle.dumps(encodage_numpy)
            # Encoder en base64
            self.encodage_facial = base64.b64encode(encodage_bytes).decode('utf-8')
        except Exception as e:
            print(f"Erreur lors de la conversion de l'encodage: {e}")
    
    def get_derniere_presence(self):
        """
        Retourne la dernière présence de cette personne
        """
        return self.presence_set.order_by('-date_presence').first()
    
    def get_nombre_presences(self):
        """
        Retourne le nombre total de présences de cette personne
        """
        return self.presence_set.count()

class Presence(models.Model):
    """
    Modèle pour enregistrer les présences des personnes
    """
    personne = models.ForeignKey(Personne, on_delete=models.CASCADE, verbose_name="Personne")
    date_presence = models.DateField(auto_now_add=True, verbose_name="Date de présence")
    heure_presence = models.TimeField(auto_now_add=True, verbose_name="Heure de présence")
    confiance = models.FloatField(default=0.0, verbose_name="Niveau de confiance")
    
    class Meta:
        verbose_name = "Présence"
        verbose_name_plural = "Présences"
        ordering = ['-date_presence', '-heure_presence']
        unique_together = ['personne', 'date_presence']  # Une présence par jour par personne
    
    def __str__(self):
        return f"{self.personne} - {self.date_presence} à {self.heure_presence}"
    
    @classmethod
    def enregistrer_presence(cls, personne, confiance=0.0):
        """
        Enregistre une présence pour une personne si elle n'existe pas déjà aujourd'hui
        """
        aujourd_hui = timezone.now().date()
        presence, created = cls.objects.get_or_create(
            personne=personne,
            date_presence=aujourd_hui,
            defaults={
                'heure_presence': timezone.now().time(),
                'confiance': confiance
            }
        )
        return presence, created 