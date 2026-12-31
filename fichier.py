import json 

def charger_films(): 
    try:
        with open("films.json", "r", encoding="utf-8") as fichier:  
            films = json.load(fichier)  

        if isinstance(films, list):
            return films 

        print("Erreur : le fichier ne contient pas une liste.")  
        return []  
    except FileNotFoundError:  
        print("Le fichier films.json n'existe pas encore.")  
        return []  

    except json.JSONDecodeError: 
        print("Erreur : le fichier JSON est incorrect.")  
        return []  

def sauvegarder_films(films):  
    try:  
        with open("films.json", "w", encoding="utf-8") as fichier:
            json.dump(films, fichier, indent=4, ensure_ascii=False)  

        print("Les données ont été enregistrées.") 

    except OSError:  
        print("Erreur lors de l'enregistrement du fichier.")