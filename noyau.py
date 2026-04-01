# ==========================================
# FICHIER : noyau.py
# Gère uniquement les données et la logique
# ==========================================

maison_pieces = []

def ajouter_piece(nom_piece):
    nouvelle_piece = {
        "nom": nom_piece,
        "eclairages": [],
        "temperature": 20
    }
    maison_pieces.append(nouvelle_piece)
    return nouvelle_piece

def ajouter_eclairage(piece_dict, nom_eclairage):
    nouvel_eclairage = {
        "nom": nom_eclairage,
        "etat": False
    }
    piece_dict["eclairages"].append(nouvel_eclairage)
    return nouvel_eclairage

def supprimer_eclairage(piece_dict, eclairage_dict):
    if eclairage_dict in piece_dict["eclairages"]:
        piece_dict["eclairages"].remove(eclairage_dict)

def modifier_eclairage(eclairage_dict, etat):
    eclairage_dict["etat"] = etat

def supprimer_piece(piece_dict):
    if piece_dict in maison_pieces:
        maison_pieces.remove(piece_dict)

def modifier_nom(piece_dict, nouveau_nom):
    piece_dict["nom"] = nouveau_nom

def modifier_temperature(piece_dict, delta):
    piece_dict["temperature"] += delta