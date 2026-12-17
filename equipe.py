from base_de_donnees import recuperer_persos_db
from constantes import TEAM_SIZE
from saisie import get_perso_choice


#               Creer une equipe
#                   recuperer perso depuis la DB
#                   Boucle tant que l'equipe n'est pas complete
#                       Afficher equipe
#                       creer la liste des persos dispo (persos, team)
#                       recuperer un choix valide (persos dispos)
#                       Ajouter le perso choisi a l'equipe
def creer_equipe(db):
    persos_db = recuperer_persos_db(db)
    equipe = []
    while not est_equipe_complete(equipe):
        # afficher_equipe(equipe)
        persos_dispo = creer_liste_persos_dispo(persos_db, equipe)
        choix = get_perso_choice(persos_dispo)
        equipe.append(persos_dispo[choix - 1])
    return equipe


def creer_liste_persos_dispo(persos_db, equipe):
    persos_dispo = persos_db.copy()
    for perso in equipe:
        if perso in persos_dispo:
            persos_dispo.remove(perso)
    return persos_dispo


def est_equipe_complete(equipe):
    return len(equipe) >= TEAM_SIZE


# Choisir un equipement
#   construire les textes a afficher pour les equipements
#   construire le message avec le nom du personnage a equiper
#   recuperer un choix valide
#   retourner l'equipement choisi


# Equiper un personnage
#   ajouter l'attaque de l'equipement a l'attaque du personnage
#   ajouter la defense de l'equipement a la defense du personnage
#   ajouter les PV de l'equipement aux PV du personnage


# Equiper l'equipe
#   recuperer les equipements
#   pour chaque personnage de l'equipe
#       choisir un equipement
#       equiper le personnage avec cet equipement