from base_de_donnees import est_nom_unique


class Joueur:
    def __init__(self, name):
        self.name = name
        self.waves = 0
        self.actual_wave = 0

    def to_db_score(self):
        return {"player_name": self.name, "waves": self.waves}


def creer_joueur(db):
    nom_joueur = recuperer_nom_valide(db)

    return Joueur(nom_joueur)


def recuperer_nom_valide(db):
    while True:
        nom = input("Entrez le nom du joueur: ")
        nom = nom.strip()
        if est_nom_valide(nom, db):
            return nom
        print("Nom invalide ou déjà utilisé, veuillez réessayer.")


def est_nom_valide(nom, db):
    if len(nom) < 3 or len(nom) > 20:
        return False
    if not est_nom_unique(nom, db):
        return False
    return True