 import requests
import json

URL = "https://api.sampleapis.com/movies/action-adventure"


def recuperer_films():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()

        films = response.json()

        if isinstance(films, list):
            print("Les films ont été récupérés avec succès.")
            return films
        else:
            print("Les données reçues ne sont pas correctes.")
            return []

    except requests.exceptions.Timeout:
        print("Le serveur met trop de temps à répondre.")

    except requests.exceptions.ConnectionError:
        print("Problème de connexion Internet.")

    except requests.exceptions.HTTPError:
        print("Une erreur est survenue au niveau du serveur.")

    except requests.exceptions.RequestException:
        print("Erreur lors de la récupération des films.")

    except ValueError:
        print("Impossible de lire les données reçues.")

    return []


def charger_films():
    try:
        with open("films.json", "r", encoding="utf-8") as fichier:
            films = json.load(fichier)

        if isinstance(films, list):
            print("Les films ont été chargés.")
            return films

        print("Le contenu du fichier est incorrect.")
        return []

    except FileNotFoundError:
        print("Le fichier films.json n'existe pas encore.")
        return []

    except json.JSONDecodeError:
        print("Le fichier JSON contient une erreur.")
        return []



def sauvegarder_films(films):
    try:
        with open("films.json", "w", encoding="utf-8") as fichier:
            json.dump(films, fichier, indent=4, ensure_ascii=False)

        print("Les films ont été enregistrés avec succès.")

    except OSError:
        print("Impossible d'enregistrer les films.")


if __name__ == "__main__":

    films = recuperer_films()

    if films:
        sauvegarder_films(films)

    liste_films = charger_films()

    print("Nombre total de films :", len(liste_films))