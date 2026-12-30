from api import recuperer_films
from fichier import charger_films, sauvegarder_films


def afficher_films(films):
    if len(films) == 0:
        print("Aucun film disponible.")
        return

    print("\n===== LISTE DES FILMS =====")

    for film in films:
        titre = film.get("title", "Titre inconnu")
        annee = film.get("year", film.get("releaseDate", "Non précisée"))

        print("Titre :", titre)
        print("Année :", annee)
        print("------------------------")

    print("Nombre total de films :", len(films))


def ajouter_film(films):
    titre = input("Donner le titre du film : ").strip()

    if titre == "":
        print("Le titre ne peut pas être vide.")
        return

    for film in films:
        if film.get("title", "").lower() == titre.lower():
            print("Ce film existe déjà.")
            return

    annee = input("Donner l'année du film : ").strip()

    nouveau_film = {
        "title": titre,
        "year": annee
    }

    films.append(nouveau_film)

    sauvegarder_films(films)

    print("Film ajouté avec succès.")


def rechercher_film(films):
    recherche = input("Donner le titre à rechercher : ").strip().lower()

    if recherche == "":
        print("Veuillez saisir un titre.")
        return

    trouve = False

    for film in films:
        titre = film.get("title", "")

        if recherche in titre.lower():
            print("\nFilm trouvé :")
            print("Titre :", titre)
            print("Année :", film.get("year", film.get("releaseDate", "Non précisée")))

            trouve = True

    if trouve == False:
        print("Aucun film trouvé.")


def actualiser_films(films):
    nouveaux_films = recuperer_films()

    if len(nouveaux_films) == 0:
        print("Impossible d'actualiser les films.")
        return

    nombre = 0

    for nouveau in nouveaux_films:
        titre = nouveau.get("title", "")

        existe = False

        for film in films:
            if film.get("title", "").lower() == titre.lower():
                existe = True
                break

        if existe == False and titre != "":
            films.append(nouveau)
            nombre = nombre + 1

    sauvegarder_films(films)

    print(nombre, "nouveaux films ajoutés.")


def menu():
    films = charger_films()

    if len(films) == 0:
        print("Chargement des films depuis l'API...")
        films = recuperer_films()
        sauvegarder_films(films)

    choix = ""

    while choix != "5":

        print("\n====== GESTIONNAIRE DE FILMS ======")
        print("1. Afficher les films")
        print("2. Ajouter un film")
        print("3. Rechercher un film")
        print("4. Actualiser depuis l'API")
        print("5. Quitter")

        choix = input("Votre choix : ").strip()

        if choix == "1":
            afficher_films(films)

        elif choix == "2":
            ajouter_film(films)

        elif choix == "3":
            rechercher_film(films)

        elif choix == "4":
            actualiser_films(films)

        elif choix == "5":
            sauvegarder_films(films)
            print("Merci d'avoir utilisé notre programme.")

        else:
            print("Choix invalide. Réessayez.")


menu()