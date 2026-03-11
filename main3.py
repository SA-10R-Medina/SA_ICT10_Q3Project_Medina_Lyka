from pyscript import document

def show_players(event=None):

    players = [
        "Aclaro","Aguilar","Amante","Banzali","Bulo","Bunado","Casimiro","Catam",
        "Co","Dhaliwal","Flores E","Flores S","Gill","Ignacio","Lajom","Lim",
        "Lucas","Mandia","Matig-a","Medina","Mendez","Miguel","Misa","Ombao",
        "Osea","Santos","Sumndad","Taguibao","Tiu","Tomas","Uy","Woo"
    ]

    player_list = document.getElementById("player-list")
    player_list.innerHTML = ""

    for player in players:
        player_list.innerHTML += f"<li>{player}</li>"