import random

from affichage import afficher_evenements
from base_de_donnees import recuperer_monstres_db


def est_entite_en_vie(entite):
    return entite["hp"] > 0


def est_equipe_en_vie(equipe):
    for membre in equipe:
        if est_entite_en_vie(membre):
            return True
    return False


def selectionner_monstre_aleatoire(monstres):
    import random
    return random.choice(monstres)


# Calculer le nombre de monstres d'une vague
#   retourner le numero de la vague, sans depasser le maximum de monstres


# Creer les monstres d'une vague
#   creer la liste vide des monstres de la vague
#   pour chaque monstre a creer dans la vague
#       selectionner un monstre aleatoire
#       ajouter une copie de ce monstre a la liste
#   retourner les monstres de la vague


def recuperer_membres_en_vie(equipe):
    membres_en_vie = []
    for membre in equipe:
        if est_entite_en_vie(membre):
            membres_en_vie.append(membre)
    return membres_en_vie


# Demander la cible au joueur
#   recuperer les monstres en vie
#   construire le texte numerote de chaque monstre en vie
#   construire le message avec le nom du personnage qui attaque
#   recuperer un choix valide
#   retourner le monstre choisi


def equipe_attaque_monstre(membres_en_vie, monstre):
    evenements = []
    for membre in membres_en_vie:
#       si au moins un monstre est en vie
        if est_entite_en_vie(monstre):
#           demander la cible au joueur
#           infliger les degats a la cible et garder la copie de tous les monstres
            evenements.append({"message": infliger_degats(membre, monstre),
                              "team": copy_team(membres_en_vie), "monster": copy_entity(monstre)})
    return evenements


def choose_target_in_team(equipe):
    return random.choice(equipe)


def infliger_degats(atk, defn):
    degats = max(atk["attack"] - defn["defense"], 1)
    defn["hp"] = max(defn["hp"] - degats, 0)
    return f"{atk['name']} inflige {degats} degats a {defn['name']}"


def copy_entity(entite):
    import copy
    return copy.deepcopy(entite)


def copy_team(equipe):
    return [copy_entity(membre) for membre in equipe]


# Faire attaquer tous les monstres
#   creer la liste vide des evenements
#   pour chaque monstre de la vague
#       si l'equipe est encore en vie
#           ajouter les evenements de l'attaque de ce monstre
#   retourner les evenements


def monstre_attaque_equipe(monstre, equipe):
    evenements = []
    if not est_entite_en_vie(monstre):
        return []
    membres_en_vie = recuperer_membres_en_vie(equipe)
    target = choose_target_in_team(membres_en_vie)
#   garder dans l'evenement la copie de tous les monstres
    evenements.append({"message": infliger_degats(monstre, target),
                      "monster": copy_entity(monstre), "team": copy_team(equipe)})
    return evenements


# lancer vague (equipe, monstre)
#   Boucle tant que monstre et equipe sont en vie
#       recuperer liste des membres de l'equipe en vie
#       equipe attaque monstre
#           Pour chaque membre de l'equipe en vie
#               attaque monstre
#       monstre attaque equipe
#           selectionner une cible
#           attaquer cible
#       afficher les evenements du tour
#           Afficher Etat des entites
#               Afficher equipe
#               Afficher Monstre
#           Affiche les evenements
#           Afficher Etat des entites
#   retourner est equipe en vie ?
def lancer_vague(joueur, equipe, monstre):
#   tant qu'au moins un monstre et un personnage sont en vie
    while est_entite_en_vie(monstre) and est_equipe_en_vie(equipe):
        # TODO: Affichage RICH
        evenements = []

        membres_en_vie = recuperer_membres_en_vie(equipe)

#       faire attaquer l'equipe sur les cibles choisies
        evenements += equipe_attaque_monstre(membres_en_vie, monstre)
#       faire attaquer tous les monstres
        evenements += monstre_attaque_equipe(monstre, equipe)

        afficher_evenements(joueur, evenements)

        # input("")

    return est_equipe_en_vie(equipe)


def lancer_combat_a_mort(db, joueur, equipe):
    monstres = recuperer_monstres_db(db)
    joueur.actual_wave = 1
    while est_equipe_en_vie(equipe):
#       creer les monstres de la vague
        monstre = copy_entity(selectionner_monstre_aleatoire(monstres))
#       lancer la vague contre tous les monstres
        victoire = lancer_vague(joueur, equipe, monstre)
        if victoire:
            joueur.actual_wave += 1
    return joueur.actual_wave