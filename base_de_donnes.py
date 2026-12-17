import os
import pymongo


# Ouvrir DB


def est_nom_unique(nom, db):
    if db["scores"].find_one({"player_name": nom}):
        return False
    return True


def recuperer_persos_db(db):
    return list(db["characters"].find())


# Recuperer les equipements
def recuperer_equipements_db(db):
#   lire la collection equipements et retourner la liste
    return list(db["equipements"].find())


def recuperer_monstres_db(db):
    return list(db["monsters"].find())


def enregistrer_score(db, score):
    db.scores.insert_one(score)


client = pymongo.MongoClient(os.getenv("MONGO_URL"))


def connect_db():
    db = client["game_db"]
    return db


def close_db():
    client.close()


def get_score_db(db):
    return list(db.scores.find())