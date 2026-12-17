from affichage import afficher_scores
from base_de_donnees import get_score_db
from constantes import TOP_SCORES_COUNT


#       2 : Afficher LeaderBoard (DB)
#           Recuperer les scores
#           Trier les scores
#           Recuperer les 3 plus grands scores [-3:-1]
#           Afficher les scores
#               pour score dans scores
#                   Afficher score
def get_sorted_scores(list_scores):
    scores = sorted(list_scores, key=lambda x: x["waves"], reverse=True)
    return scores


def get_top_scores(list_scores):
    scores = get_sorted_scores(list_scores)
    return scores[:TOP_SCORES_COUNT]


def afficher_leaderboard(db):
    scores_db = get_score_db(db)
    scores = get_top_scores(scores_db)
    afficher_scores(scores)


def afficher_leaderboard_joueur(db, player):
    scores_db = get_score_db(db)
    scores_db.append(player)
    scores = get_top_scores(scores_db)
    afficher_scores(scores)