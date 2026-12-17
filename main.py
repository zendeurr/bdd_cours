from affichage import attendre_entree
from base_de_donnees import close_db, connect_db
from classement import afficher_leaderboard
from jeu import lancer_jeu
from saisie import get_menu_choice


def main():
    db = connect_db()
    while True:
        choice = get_menu_choice()
        lancer_processus(choice, db)


def lancer_processus(choice, db):
    if choice == 1:
        lancer_jeu(db)
    elif choice == 2:
        afficher_leaderboard(db)
#       attendre que le joueur appuie sur Entree
        attendre_entree()
    elif choice == 3:
        close_db()
        print("Fermeture du programme")
        exit()
    else:
        print("Choix invalide")


main()