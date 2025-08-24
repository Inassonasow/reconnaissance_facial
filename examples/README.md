# 🎯 Système de Présence avec Reconnaissance Faciale

Un système moderne de gestion de présence utilisant la reconnaissance faciale et Django pour automatiser l'enregistrement des présences.

## 🚀 Fonctionnalités

### ✨ Reconnaissance Faciale en Temps Réel
- **Détection automatique** des visages via webcam
- **Reconnaissance** des personnes enregistrées
- **Enregistrement automatique** des présences
- **Interface intuitive** avec feedback visuel

### 📊 Tableau de Bord Complet
- **Statistiques en temps réel** des présences
- **Liste des personnes** avec leurs informations
- **Historique détaillé** des présences par personne
- **Graphiques interactifs** pour l'analyse

### 🎨 Interface Moderne
- **Design responsive** avec Bootstrap 5
- **Sidebar de navigation** intuitive
- **Cartes de statistiques** colorées
- **Animations fluides** et transitions

### 🔧 Gestion des Données
- **Base de données SQLite** (configurable)
- **Stockage sécurisé** des encodages faciaux
- **API REST** pour les interactions
- **Interface d'administration** Django

## 🛠️ Technologies Utilisées

### Backend
- **Django 4.2** - Framework web Python
- **face_recognition** - Bibliothèque de reconnaissance faciale
- **OpenCV** - Traitement d'images
- **NumPy** - Calculs numériques
- **Pillow** - Manipulation d'images

### Frontend
- **Bootstrap 5** - Framework CSS
- **Font Awesome** - Icônes
- **Chart.js** - Graphiques interactifs
- **JavaScript ES6+** - Interactivité

### Base de Données
- **SQLite** - Base de données légère
- **Django ORM** - Gestion des modèles

## 📁 Structure du Projet

```
attendance_system/
├── attendance_system/          # Configuration Django
│   ├── __init__.py
│   ├── settings.py            # Configuration du projet
│   ├── urls.py               # URLs principales
│   └── wsgi.py               # Configuration WSGI
├── face_recognition_app/      # Application principale
│   ├── __init__.py
│   ├── admin.py              # Interface d'administration
│   ├── models.py             # Modèles de données
│   ├── views.py              # Vues et logique métier
│   ├── forms.py              # Formulaires
│   └── urls.py               # URLs de l'application
├── templates/                # Templates HTML
│   ├── base.html             # Template de base
│   └── face_recognition_app/ # Templates spécifiques
│       ├── home.html         # Page d'accueil
│       ├── dashboard.html    # Tableau de bord
│       ├── ajouter_personne.html
│       ├── detail_personne.html
│       └── statistiques.html
├── static/                   # Fichiers statiques
├── media/                    # Fichiers uploadés
│   └── photos/              # Photos des personnes
├── manage.py                # Script de gestion Django
└── README.md               # Documentation
```

## 🚀 Installation et Configuration

### 1. Prérequis
- Python 3.8+
- pip
- Webcam fonctionnelle

### 2. Installation des Dépendances

```bash
# Activer l'environnement virtuel
monenv\Scripts\activate

# Installer les dépendances
pip install django opencv-python face-recognition pillow
```

### 3. Configuration de la Base de Données

```bash
# Créer les migrations
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# Créer un superutilisateur
python manage.py createsuperuser
```

### 4. Lancement du Serveur

```bash
# Démarrer le serveur de développement
python manage.py runserver
```

L'application sera accessible à l'adresse : `http://127.0.0.1:8000/`

## 📖 Utilisation

### 🔐 Accès Administrateur
- URL : `http://127.0.0.1:8000/admin/`
- Utilisez les identifiants du superutilisateur créé

### 🏠 Page d'Accueil
- **Démarrer la caméra** : Cliquez sur le bouton "Démarrer la caméra"
- **Reconnaissance automatique** : Le système détecte et reconnaît automatiquement
- **Nouvelle personne** : Si non reconnue, remplissez le formulaire d'enregistrement

### 📊 Tableau de Bord
- **Vue d'ensemble** : Statistiques générales
- **Liste des personnes** : Gestion des utilisateurs
- **Actions** : Voir détails, simuler présence, supprimer

### 📈 Statistiques
- **Graphiques interactifs** : Évolution des présences
- **Top des présences** : Classement des personnes
- **Analyses détaillées** : Répartition par jour/heure

## 🔧 Configuration Avancée

### Modifier les Paramètres de Reconnaissance

Dans `face_recognition_app/views.py` :

```python
# Seuil de confiance pour la reconnaissance
seuil_confiance = 0.6  # Valeur entre 0 et 1

# Fréquence de détection automatique
setInterval(() => {
    // Détection toutes les 3 secondes
}, 3000);
```

### Personnaliser l'Interface

Modifiez les fichiers dans `templates/` et `static/` pour adapter l'apparence.

### Changer la Base de Données

Dans `attendance_system/settings.py` :

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',  # PostgreSQL
        'NAME': 'your_db_name',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## 🐛 Dépannage

### Problèmes Courants

1. **Erreur de caméra**
   - Vérifiez les permissions du navigateur
   - Assurez-vous qu'aucune autre application n'utilise la caméra

2. **Erreur de reconnaissance**
   - Vérifiez l'éclairage
   - Assurez-vous que le visage est bien visible
   - Ajustez le seuil de confiance si nécessaire

3. **Erreur de dépendances**
   - Réinstallez les packages : `pip install -r requirements.txt`
   - Vérifiez la version de Python (3.8+)

### Logs et Debug

Activez le mode debug dans `settings.py` :

```python
DEBUG = True
```

## 🔒 Sécurité

### Bonnes Pratiques
- **Changer la clé secrète** en production
- **Utiliser HTTPS** en production
- **Configurer les permissions** de fichiers
- **Sauvegarder régulièrement** la base de données

### Protection des Données
- Les encodages faciaux sont **chiffrés** en base64
- Les photos sont stockées de manière **sécurisée**
- **Authentification** requise pour l'administration

## 📈 Fonctionnalités Futures

- [ ] **Export PDF/Excel** des rapports
- [ ] **Notifications** par email/SMS
- [ ] **API REST** complète
- [ ] **Application mobile** native
- [ ] **Reconnaissance multi-visages**
- [ ] **Intégration LDAP/Active Directory**
- [ ] **Tableau de bord temps réel**
- [ ] **Géolocalisation** des présences

## 🤝 Contribution

1. Fork le projet
2. Créez une branche feature (`git checkout -b feature/AmazingFeature`)
3. Committez vos changements (`git commit -m 'Add some AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrez une Pull Request

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 👥 Auteurs

- **Votre Nom** - *Développement initial* - [VotreGitHub](https://github.com/votre-username)

## 🙏 Remerciements

- [face_recognition](https://github.com/ageitgey/face_recognition) - Bibliothèque de reconnaissance faciale
- [Django](https://www.djangoproject.com/) - Framework web
- [Bootstrap](https://getbootstrap.com/) - Framework CSS
- [Chart.js](https://www.chartjs.org/) - Bibliothèque de graphiques

---

**⭐ N'oubliez pas de donner une étoile au projet si vous l'aimez !** 