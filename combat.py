import random

from affichage import afficher_evenements
from base_de_donnees import recuperer_monstres_db
from constantes import MONSTRES_MAX
from saisie import error_message_choice, get_valid_choice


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
def calculer_nombre_monstres(numero_vague):
#   retourner le numero de la vague, sans depasser le maximum de monstres
    return min(numero_vague, MONSTRES_MAX)


# Creer les monstres d'une vague
def creer_monstres_vague(monstres, numero_vague):
#   creer la liste vide des monstres de la vague
    vague = []
#   pour chaque monstre a creer dans la vague
    for _ in range(calculer_nombre_monstres(numero_vague)):
#       selectionner un monstre aleatoire
        monstre = selectionner_monstre_aleatoire(monstres)
#       ajouter une copie de ce monstre a la liste
        vague.append(copy_entity(monstre))
#   retourner les monstres de la vague
    return vague


def recuperer_membres_en_vie(equipe):
    membres_en_vie = []
    for membre in equipe:
        if est_entite_en_vie(membre):
            membres_en_vie.append(membre)
    return membres_en_vie


# Demander la cible au joueur
def demander_cible(membre, monstres):
#   recuperer les monstres en vie
    cibles = recuperer_membres_en_vie(monstres)
#   construire le texte numerote de chaque monstre en vie
    textes = [f"{i}. {m['name']} - HP: {m['hp']}" for i, m in enumerate(cibles, 1)]
#   construire le message avec le nom du personnage qui attaque
    message = f"Quelle cible pour {membre['name']} ?"
#   recuperer un choix valide
    choix = get_valid_choice(message, textes, error_message_choice)
#   retourner le monstre choisi
    return cibles[choix - 1]


def equipe_attaque_monstre(membres_en_vie, monstres):
    evenements = []
    for membre in membres_en_vie:
#       si au moins un monstre est en vie
        if est_equipe_en_vie(monstres):
#           demander la cible au joueur
            cible = demander_cible(membre, monstres)
#           infliger les degats a la cible et garder la copie de tous les monstres
            evenements.append({"message": infliger_degats(membre, cible),
                              "team": copy_team(membres_en_vie), "monsters": copy_team(monstres)})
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
def faire_attaquer_monstres(monstres, equipe):
#   creer la liste vide des evenements
    evenements = []
#   pour chaque monstre de la vague
    for monstre in monstres:
#       si l'equipe est encore en vie
        if est_equipe_en_vie(equipe):
#           ajouter les evenements de l'attaque de ce monstre
            evenements += monstre_attaque_equipe(monstre, equipe, monstres)
#   retourner les evenements
    return evenements


def monstre_attaque_equipe(monstre, equipe, monstres):
    evenements = []
    if not est_entite_en_vie(monstre):
        return []
    membres_en_vie = recuperer_membres_en_vie(equipe)
    target = choose_target_in_team(membres_en_vie)
#   garder dans l'evenement la copie de tous les monstres
    evenements.append({"message": infliger_degats(monstre, target),
                      "monsters": copy_team(monstres), "team": copy_team(equipe)})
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
def lancer_vague(joueur, equipe, monstres):
#   tant qu'au moins un monstre et un personnage sont en vie
    while est_equipe_en_vie(monstres) and est_equipe_en_vie(equipe):
        evenements = []

        membres_en_vie = recuperer_membres_en_vie(equipe)

#       faire attaquer l'equipe sur les cibles choisies
        evenements += equipe_attaque_monstre(membres_en_vie, monstres)
#       faire attaquer tous les monstres
        evenements += faire_attaquer_monstres(monstres, equipe)

        afficher_evenements(joueur, evenements)

    return est_equipe_en_vie(equipe)


def lancer_combat_a_mort(db, joueur, equipe):
    monstres = recuperer_monstres_db(db)
    joueur.actual_wave = 1
    while est_equipe_en_vie(equipe):
#       creer les monstres de la vague
        vague = creer_monstres_vague(monstres, joueur.actual_wave)
#       lancer la vague contre tous les monstres
        victoire = lancer_vague(joueur, equipe, vague)
        if victoire:
            joueur.actual_wave += 1
#   retourner le nombre de vagues survecues, sans la vague perdue
    return joueur.actual_wave - 1