import requests

URL = "https://api.sampleapis.com/movies/action-adventure"


def recuperer_films():
    try:
        response = requests.get(URL, timeout=10)

        response.raise_for_status()

        films = response.json()

        if not isinstance(films, list):
            print("Erreur : format des données incorrect.")
            return []

        print("Les films ont été récupérés avec succès.")

        return films

    except requests.exceptions.Timeout:
        print("Erreur : le serveur met trop de temps à répondre.")

    except requests.exceptions.ConnectionError:
        print("Erreur : vérifiez votre connexion Internet.")

    except requests.exceptions.HTTPError:
        print("Erreur : problème avec le serveur.")

    except requests.exceptions.RequestException:
        print("Erreur lors de la connexion à l'API.")

    except ValueError:
        print("Erreur : impossible de lire les données JSON.")

    return []