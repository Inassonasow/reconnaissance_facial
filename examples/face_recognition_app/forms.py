from django import forms
from .models import Personne

class PersonneForm(forms.ModelForm):
    """
    Formulaire pour ajouter/modifier une personne
    """
    class Meta:
        model = Personne
        fields = ['nom', 'prenom', 'photo']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Entrez le nom'
            }),
            'prenom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Entrez le prénom'
            }),
            'photo': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            })
        }
        labels = {
            'nom': 'Nom',
            'prenom': 'Prénom',
            'photo': 'Photo'
        }
    
    def clean(self):
        """
        Validation personnalisée
        """
        cleaned_data = super().clean()
        nom = cleaned_data.get('nom')
        prenom = cleaned_data.get('prenom')
        
        if nom and prenom:
            # Vérifier si une personne avec le même nom et prénom existe déjà
            if Personne.objects.filter(nom__iexact=nom, prenom__iexact=prenom).exists():
                raise forms.ValidationError(
                    'Une personne avec ce nom et prénom existe déjà.'
                )
        
        return cleaned_data 