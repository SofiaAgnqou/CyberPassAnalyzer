import string
import random
import getpass
import math
import time
from colorama import Fore, Style, Back, init
init(autoreset=True)
def saisir_mot_de_passe():
    choix = input("Voulez-vous cacher votre mot de passe pendant la saisie ? (o/n) : ").strip().lower()
    if choix == 'o':
        mot = getpass.getpass("Entrez votre mot de passe (caché) : ")
        print("Mot de passe saisi :", '*' * len(mot))
    else:
        mot = input("Entrez votre mot de passe : ")
    return mot

def est_mot_de_passe_puissant(mdp):
    contient_minuscule = any(c.islower() for c in mdp)
    contient_majuscule = any(c.isupper() for c in mdp)
    contient_chiffre = any(c.isdigit() for c in mdp)
    contient_special = any(c in string.punctuation for c in mdp)
    longueur_ok = len(mdp) >= 12

    criteres = {
        "minuscule": contient_minuscule,
        "majuscule": contient_majuscule,
        "chiffre": contient_chiffre,
        "caractère spécial": contient_special,
        "longueur ": longueur_ok
    }

    score = 0
    for nom, x in criteres.items():
        if x:
            score += 1
        else:
            print("Critère manquant :", nom)

    return score == 5, score

def generer_mot_de_passe(taille, nombre):
    resmdp = []

    lettres_majuscules = string.ascii_uppercase
    lettres_minuscules = string.ascii_lowercase
    chiffres = string.digits
    caracteres_speciaux = string.punctuation
    tous_les_caracteres = lettres_majuscules + lettres_minuscules + chiffres + caracteres_speciaux

    for i in range(nombre):
        mot_de_passe = [
            random.choice(lettres_majuscules),
            random.choice(lettres_minuscules),
            random.choice(chiffres),
            random.choice(caracteres_speciaux)
        ]
        mot_de_passe += random.choices(tous_les_caracteres, k=taille - 4)
        random.shuffle(mot_de_passe)
        resmdp.append(''.join(mot_de_passe))

    return resmdp

def generer_mot_de_passe_pers(taille, nbr):
    resmdp = []
    tous_les_caracteres = ""

    types_caracteres = {
        "majuscules": string.ascii_uppercase,
        "minuscules": string.ascii_lowercase,
        "chiffres": string.digits,
        "caractères spéciaux": string.punctuation
    }

    for nom, caracteres in types_caracteres.items():
        reponse = input(f"Voulez-vous inclure des {nom}? (o/n) : ").strip().lower()
        if reponse == 'o':
            tous_les_caracteres += caracteres

    if not tous_les_caracteres:
        print("Erreur : vous devez choisir au moins un type de caractère.")
        return []

    for i in range(nbr):
        mot_de_passe = ''.join(random.choices(tous_les_caracteres, k=taille))
        resmdp.append(mot_de_passe)

    return resmdp

def est_dans_dictionnaire(mot_de_passe, fichier_dictionnaire=r"C:\Users\PC\Desktop\cyber securite\mot de pasee\mini_rockyou.txt"):
    try:
        with open(fichier_dictionnaire, 'r', encoding='utf-8', errors='ignore') as f:
            for ligne in f:
                if mot_de_passe.strip() == ligne.strip():
                    return True, None  # trouvé
        return False, None  # pas trouvé dans le fichier
    except FileNotFoundError:
        return False, "fichier_introuvable"

def estimer_temps_craquage(mdp):
    charset = 0
    if any(c.islower() for c in mdp): charset += 26
    if any(c.isupper() for c in mdp): charset += 26
    if any(c.isdigit() for c in mdp): charset += 10
    if any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?/~" for c in mdp): charset += 32
    
    combinaison = charset ** len(mdp)
    guess_par_seconde = 1e9  # 1 milliard de tentatives/sec (valeur moyenne)
    secondes = combinaison / guess_par_seconde

    duree = time.strftime("%Hh:%Mm:%Ss", time.gmtime(secondes)) if secondes < 86400 else f"{secondes/86400:.2f} jours"
    return duree



def menu():
    while True:
        print(Fore.CYAN + "=" * 50)
        print(Fore.YELLOW + Style.BRIGHT + "       SECUREPASS+ - MENU PRINCIPAL")
        print(Fore.CYAN + "=" * 50)
        print(Fore.GREEN + "1. Générer un mot de passe personnalisé")
        print(Fore.GREEN + "2. Générer un mot de passe standard")
        print(Fore.GREEN + "3. Vérifier la puissance d’un mot de passe")
        print(Fore.GREEN + "4. Vérifier si un mot de passe est commun")
        print(Fore.RED + "0. Quitter")
        print(Fore.CYAN + "=" * 50)

        try:
            choix = int(input(Fore.WHITE + Style.BRIGHT + "Entrez votre choix : "))
        except ValueError:
            print(Fore.RED + "Veuillez entrer un nombre valide.")
            continue

        if choix == 1:
            taille = int(input("Taille du mot de passe (min 12) : "))
            while taille < 12:
                taille = int(input("Taille insuffisante. Recommencez (min 12) : "))
            nombre = int(input("Combien de mots de passe voulez-vous générer ? "))
            mdps = generer_mot_de_passe(taille, nombre)
            print(Fore.MAGENTA + "\nMots de passe générés :")
            for i, m in enumerate(mdps, 1):
                print(f"{i}. {m}")

        elif choix == 2:
            taille = int(input("Taille du mot de passe (min 12) : "))
            while taille < 12:
                taille = int(input("Taille insuffisante. Recommencez (min 12) : "))
            nombre = int(input("Combien de mots de passe voulez-vous générer ? "))
            mdps = generer_mot_de_passe_pers(taille, nombre)
            print(Fore.MAGENTA + "\nMots de passe générés :")
            for i, m in enumerate(mdps, 1):
                print(f"{i}. {m}")

        elif choix == 3:
            mdp = saisir_mot_de_passe()
            est_puissant, score = est_mot_de_passe_puissant(mdp)
            if est_puissant:
                print(Fore.GREEN + "Mot de passe puissant ")
            else:
                print(Fore.RED + f"Mot de passe faible ({score}/5). Améliore-le ")

        elif choix == 4:
            mot = saisir_mot_de_passe()
            resultat, erreur = est_dans_dictionnaire(mot)
            if erreur == "fichier_introuvable":
                print(Fore.RED + " Le fichier de dictionnaire est introuvable.")
            elif resultat:
                print(Fore.RED + " Le mot de passe est commun et a été trouvé dans une base de données de hackers !")
            else:
                print(Fore.GREEN + " Ce mot de passe n’est pas connu dans les listes de hackers.")

        
        elif choix == 0:
            print(Fore.YELLOW + Style.BRIGHT + "Fermeture du programme. À bientôt 👋")
            break

        else:
            print(Fore.RED + "Choix invalide. Réessayez.")
menu()