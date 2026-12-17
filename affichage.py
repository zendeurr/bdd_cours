import os
from time import sleep

from rich.console import Console
from rich.panel import Panel
from rich.columns import Columns
from rich.align import Align

from constantes import TEAM_SIZE


def afficher_score(joueur):
    print(f"Score de {joueur.name}: {joueur.waves}")


def afficher_equipe(equipe):
    for i in range(TEAM_SIZE):
        if i < len(equipe):
            print(f"{i + 1}. {create_perso_message(equipe[i])}")
        else:
            print(f"{i + 1}. [Vide]")


def create_perso_message(perso):
    return f"{perso['name']} - ATK : {perso['attack']} - HP : {perso['hp']} - DEF : {perso['defense']}"


def creer_titre_tour(player):
    Title = f"Tour de {player.name} - Vague {player.actual_wave}"
    en_tete = Panel(
        Align.center(Title, style=f"bold blue"),
        border_style="blue"
    )
    return en_tete


def creer_text_equipe(equipe):
    return "\n".join([f"{membre['name']} - HP: {membre['hp']}" for membre in equipe])


def creer_team_panel(equipe):
    text_equipe = creer_text_equipe(equipe)
    col_team = Panel(text_equipe, title="🟢 Equipe",
                     border_style="green", expand=True)
    return col_team


def creer_monstre_panel(monstres):
#   ecrire une ligne par monstre, comme pour l'equipe
    text_monstre = creer_text_equipe(monstres)
    col_monstre = Panel(text_monstre, title="🔴 Monstres",
                        border_style="red", expand=True)
    return col_monstre


console = Console()


def creer_infos_panel(evenement):
    message = evenement["message"]
    panel = Panel(message, title="Infos", border_style="yellow", expand=True)
    return panel


def afficher_evenements(player, evenements):
    titre_tour = creer_titre_tour(player)
    for evenement in evenements:
        clear_console()

        team = creer_team_panel(evenement["team"])
#       creer le panneau avec tous les monstres
        monster = creer_monstre_panel(evenement["monsters"])
        infos = creer_infos_panel(evenement)
        console.print(titre_tour)
        console.print(Columns([team, infos, monster]))

        sleep(2)


def clear_console():
    # 'nt' correspond à Windows, 'posix' correspond à Linux et macOS
    os.system('cls' if os.name == 'nt' else 'clear')


def afficher_scores(scores):
    for score in scores:
        print(f"{score['player_name']} : {score['waves']}")
    sleep(0.5)


# Attendre que le joueur appuie sur Entree
def attendre_entree():
#   afficher un message et attendre la touche Entree
    input("Appuyez sur Entree pour continuer...")