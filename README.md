# School Manager

## Description
Application web Django permettant de consulter la liste des étudiants,
des enseignants et des cours d'une école.

## Prérequis
- Windows 10 ou 11
- Python 3 (avec pip)
- Git

## Installation
```powershell
git clone https://github.com/asow050105-isepat/school_manager.git
cd school_manager
python -m venv venv
```

## Activation du venv
```powershell
.\venv\Scripts\Activate.ps1
```

## Installation de Django
```powershell
pip install -r requirements.txt
```

## Lancement du serveur
```powershell
python manage.py runserver
```

## URLs disponibles
| URL | Contenu |
| --- | --- |
| `/` | Accueil avec liens |
| `/students/` | Liste des étudiants |
| `/students/<id>/` | Détail d'un étudiant |
| `/teachers/` | Liste des enseignants |
| `/courses/` | Liste des cours |
| `/about/` | Présentation de l'école |

# Abou Sow