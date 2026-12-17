from affichage import create_perso_message
from base_de_donnees import recuperer_equipements_db, recuperer_persos_db
from constantes import TEAM_SIZE
from saisie import error_message_choice, get_perso_choice, get_valid_choice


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
def choisir_equipement(perso, equipements):
#   construire les textes a afficher pour les equipements
    textes = [create_perso_message(equipement) for equipement in equipements]
#   construire le message avec le nom du personnage a equiper
    message = f"Choisissez un equipement pour {perso['name']} :"
#   recuperer un choix valide
    choix = get_valid_choice(message, textes, error_message_choice)
#   retourner l'equipement choisi
    return equipements[choix - 1]


# Equiper un personnage
def equiper_personnage(perso, equipement):
#   ajouter l'attaque de l'equipement a l'attaque du personnage
    perso["attack"] += equipement["attack"]
#   ajouter la defense de l'equipement a la defense du personnage
    perso["defense"] += equipement["defense"]
#   ajouter les PV de l'equipement aux PV du personnage
    perso["hp"] += equipement["hp"]


# Equiper l'equipe
def equiper_equipe(db, equipe):
#   recuperer les equipements
    equipements = recuperer_equipements_db(db)
#   si la base ne contient aucun equipement, ne rien faire
    if not equipements:
        return
#   pour chaque personnage de l'equipe
    for perso in equipe:
#       choisir un equipement
        equipement = choisir_equipement(perso, equipements)
#       equiper le personnage avec cet equipement
        equiper_personnage(perso, equipement)