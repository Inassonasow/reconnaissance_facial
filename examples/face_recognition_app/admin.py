from django.contrib import admin
from .models import Personne, Presence

@admin.register(Personne)
class PersonneAdmin(admin.ModelAdmin):
    """
    Configuration de l'interface d'administration pour le modèle Personne
    """
    list_display = ['prenom', 'nom', 'date_creation', 'get_nombre_presences', 'get_derniere_presence']
    list_filter = ['date_creation']
    search_fields = ['nom', 'prenom']
    readonly_fields = ['date_creation']
    
    def get_nombre_presences(self, obj):
        return obj.get_nombre_presences()
    get_nombre_presences.short_description = 'Nombre de présences'
    
    def get_derniere_presence(self, obj):
        derniere = obj.get_derniere_presence()
        return derniere.date_presence if derniere else 'Aucune'
    get_derniere_presence.short_description = 'Dernière présence'

@admin.register(Presence)
class PresenceAdmin(admin.ModelAdmin):
    """
    Configuration de l'interface d'administration pour le modèle Presence
    """
    list_display = ['personne', 'date_presence', 'heure_presence', 'confiance']
    list_filter = ['date_presence', 'personne']
    search_fields = ['personne__nom', 'personne__prenom']
    readonly_fields = ['date_presence', 'heure_presence']
    date_hierarchy = 'date_presence' 