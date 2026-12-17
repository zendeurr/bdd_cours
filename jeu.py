from affichage import afficher_score, attendre_entree
from base_de_donnees import enregistrer_score
from classement import afficher_leaderboard_joueur
from combat import lancer_combat_a_mort
from equipe import creer_equipe, equiper_equipe
from joueur import creer_joueur
from saisie import replay


def lancer_jeu(db):
    joueur = creer_joueur(db)

    while True:
        equipe = creer_equipe(db)
#       equiper l'equipe
        equiper_equipe(db, equipe)
        waves = lancer_combat_a_mort(db, joueur, equipe)
        joueur.waves = waves
        afficher_score(joueur)
        afficher_leaderboard_joueur(db, joueur.to_db_score())
#       enregistrer le score de cette partie
        enregistrer_score(db, joueur.to_db_score())
#       attendre que le joueur appuie sur Entree
        attendre_entree()
        if not replay():
            break