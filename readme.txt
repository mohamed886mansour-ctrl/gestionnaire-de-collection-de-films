# Collection de films

Programme console qui récupère des films d'action/aventure via l'API
https://api.sampleapis.com (gratuite, sans clé) et enregistre votre collection
dans `films.json`.

## Installation et lancement
    pip install requests
    python main.py

## Fichiers
- `api.py` : appel à l'API et erreurs réseau
- `stockage.py` : lecture et écriture du fichier JSON
- `main.py` : menu et saisie