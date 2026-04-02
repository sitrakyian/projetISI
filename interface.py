# ==========================================
# FICHIER : interface.py
# ==========================================
from tkinter import *
import noyau as N  # Import du fichier métier comme dans le cours (lib.calculs as C)

# -- DÉCLARATION DE L'INTERFACE PRINCIPALE --
# Tout est déclaré à la racine, Python les rend accessibles aux fonctions en dessous
ma_fenetre = Tk()
ma_fenetre.title("DOMOTIQUE")


zone_pieces = Frame(ma_fenetre)
zone_pieces.grid(row=1, column=0, padx=5, pady=5, sticky='nsew')


# Liste pour empêcher le nettoyage mémoire (Garbage Collector) d'effacer les variables Tkinter
references_variables = []

# -- DÉFINITION DES FONCTIONS D'AFFICHAGE --
def afficher_toutes_les_pieces():
    # 1. On vide visuellement l'écran
    for widget in zone_pieces.winfo_children():
        widget.destroy()
        
    # Label avant la liste des pièces
    Label(zone_pieces, text="Liste des pièces :", font=("Arial", 12, "bold")).grid(row=0, column=0, columnspan=3, sticky="w", padx=5, pady=5)

    # 2. On recrée l'affichage à partir des données à jour de noyau.py
    for index, piece_dict in enumerate(N.maison_pieces):
        # Calcul pour placer en grille 
        ligne = (index // 4) + 1
        colonne = index % 4
        
        frame_piece = Frame(zone_pieces, bd=2, relief=GROOVE)
        frame_piece.grid(row=ligne, column=colonne, padx=10, pady=10, sticky="nsew")
        
        # Titre
        Label(frame_piece, text=f" {piece_dict['nom']} ", font=("Arial", 11, "bold")).grid(row=0, column=0, columnspan=2, pady=5)
        
        # Sous-section Éclairages
        Label(frame_piece, text="Éclairages :", font=("Arial", 9, "underline")).grid(row=1, column=0, sticky="w", padx=5)
        frame_eclairages = Frame(frame_piece)
        frame_eclairages.grid(row=2, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
        
        for i, eclairage in enumerate(piece_dict["eclairages"]):
            Label(frame_eclairages, text=f"{eclairage['nom']} :").grid(row=i, column=0, sticky="w", padx=2)
            
            var_ecl = BooleanVar(value=eclairage["etat"])
            references_variables.append(var_ecl)
            
            lbl_status = Label(frame_eclairages,text=" Éteint ",bg="gray",fg="white",width=8)

            if eclairage["etat"]:
                lbl_status.config(text=" Allumé ", bg="lightgreen", fg="black" )  
            def cmd_ecl(ecl=eclairage, lbl=lbl_status, var=var_ecl):
                N.modifier_eclairage(ecl, var.get())
                if ecl["etat"]:
                    lbl.config(text=" Allumé ", bg="lightgreen", fg="black" )
                else:
                    lbl.config(text=" Éteint ", bg="gray", fg="white")

            def cmd_suppr_ecl(ecl=eclairage, p=piece_dict):
                N.supprimer_eclairage(p, ecl)
                afficher_toutes_les_pieces() # Actualise tout l'écran
            
            Radiobutton(frame_eclairages, text="ON", variable=var_ecl, value=True, command=cmd_ecl).grid(row=i, column=1)
            Radiobutton(frame_eclairages, text="OFF", variable=var_ecl, value=False, command=cmd_ecl).grid(row=i, column=2)
            lbl_status.grid(row=i, column=3, padx=5)
            Button(frame_eclairages, text="X", fg="red", command=cmd_suppr_ecl).grid(row=i, column=4, padx=2)
            
        # Sous-section Température
        Label(frame_piece, text="Température :", font=("Arial", 9, "underline")).grid(row=3, column=0, sticky="w", padx=5, pady=(5,0))
        frame_temp = Frame(frame_piece)
        frame_temp.grid(row=4, column=0, columnspan=2, pady=5)
        
        lbl_temp = Label(frame_temp, text=f"{piece_dict['temperature']} °C", font=("Arial", 11, "bold"), width=5)
        
        def cmd_aug_temp(p=piece_dict, l=lbl_temp):
            N.modifier_temperature(p, 1)
            l.config(text=f"{p['temperature']} °C")
            
        def cmd_dim_temp(p=piece_dict, l=lbl_temp):
            N.modifier_temperature(p, -1)
            l.config(text=f"{p['temperature']} °C")
            
        Button(frame_temp, text=" - ", command=cmd_dim_temp).grid(row=0, column=0, padx=5)
        lbl_temp.grid(row=0, column=1)
        Button(frame_temp, text=" + ", command=cmd_aug_temp).grid(row=0, column=2, padx=5)
        
        # Bouton pour ouvrir la fenêtre Toplevel des réglages
        Button(frame_piece, text="Réglages...", command=lambda p=piece_dict: afficher_fenetre_reglages(p)).grid(row=5, column=1, sticky="e", padx=5, pady=5)


def afficher_fenetre_reglages(piece_dict):
    fenetre_reglages = Toplevel(ma_fenetre)  
    fenetre_reglages.grid_columnconfigure(0, weight=1)
    fenetre_reglages.title(f"Réglages - {piece_dict['nom']}")


    Label(fenetre_reglages, text="Modifier le nom de la pièce", font=("Arial", 12, "bold")).grid(row=0, column=0, sticky="w",padx=10, pady=5)

    Label(fenetre_reglages, text="Nouveau nom :").grid(row=1, column=0,padx=(15,0), pady=5, sticky="w")
    entree_nom = Entry(fenetre_reglages, width=15)
    entree_nom.insert(0, piece_dict["nom"])
    entree_nom.grid(row=1, column=1,padx=10, pady=5,sticky="w")
    
    def cmd_sauvegarder_nom():
        nouveau_nom = entree_nom.get()
        if nouveau_nom:
            N.modifier_nom(piece_dict, nouveau_nom)
            afficher_toutes_les_pieces()
            fenetre_reglages.title(f"Réglages - {nouveau_nom}")

    Button(fenetre_reglages, text="Enregistrer",bg="lightgreen", fg="black", command=cmd_sauvegarder_nom).grid(row=1, column=2,padx=(5,10), pady=5,sticky="w")
    

    Label(fenetre_reglages, text="Ajouter un éclairage", font=("Arial", 12, "bold")).grid(row=2, column=0,pady=(10, 5),padx=(10,0), sticky="w")

    Label(fenetre_reglages, text="Nouvel éclairage :").grid(row=3, column=0, padx=(15,0),pady=5, sticky="w")
    entree_nom_ecl = Entry(fenetre_reglages, width=15)
    entree_nom_ecl.grid(row=3, column=1, padx=10, pady=5,sticky="w")
    
    def cmd_ajouter_ecl():
        nom_ecl = entree_nom_ecl.get()
        if nom_ecl:
            N.ajouter_eclairage(piece_dict, nom_ecl)
            afficher_toutes_les_pieces()
            entree_nom_ecl.delete(0, END)
            
    Button(fenetre_reglages, text="Ajouter",bg="lightgreen", fg="black", command=cmd_ajouter_ecl).grid(row=3, column=2,padx=(5,10), pady=5,sticky="w")

    def cmd_supprimer_piece():
        fenetre_confirmation = Toplevel(fenetre_reglages)
        fenetre_confirmation.title("Confirmer")
        Label(fenetre_confirmation, text=f"Voulez_vous Supprimer la pièce {piece_dict['nom']} ?").grid(row=0, column=0, padx=15, pady=(5,10))
        
        def confirmation_positive():
            N.supprimer_piece(piece_dict)
            afficher_toutes_les_pieces()
            fenetre_confirmation.destroy()
            fenetre_reglages.destroy()
        
        fram_bnt_confirmation = Frame(fenetre_confirmation)
        fram_bnt_confirmation.grid(row=1, column=0, pady=10)
        Button(fram_bnt_confirmation,font=('Arial', 10, 'bold'), text="Non", width=8, command=fenetre_confirmation.destroy).grid(row=0, column=0, padx=5)
        Button(fram_bnt_confirmation,font=('Arial', 10, 'bold'), text="Oui", fg="white", bg="red", width=8, command=confirmation_positive).grid(row=0, column=1, padx=5)

    Button(fenetre_reglages, text="Supprimer la pièce",bg="red", fg="white", font=("Arial", 10), command=cmd_supprimer_piece).grid(row=4, column=0, pady=15, columnspan=3)

def cmd_ajouter_piece_principale():
    nom = entree_ajout_nom.get()
    if nom:
        nouvelle = N.ajouter_piece(nom)
        N.ajouter_eclairage(nouvelle, "Lumière principale")
        afficher_toutes_les_pieces()
        entree_ajout_nom.delete(0, END)
        msg_ajout.config(text="")
    else:
        msg_ajout.config(text="Veuillez saisir un nom.")


#  CRÉATION DU FRAME D'AJOUT DE PIÈCE 
frame_menu = Frame(ma_fenetre, bd=2, relief=GROOVE, pady=5)
frame_menu.grid(row=0, column=0, pady=5, padx=10)

Label(frame_menu, text="Nom de la pièce :", fg="black").grid(row=0, column=0, padx=5, pady=5)

entree_ajout_nom = Entry(frame_menu, width=20, fg="gray")
entree_ajout_nom.grid(row=0, column=1, padx=5, pady=2)
entree_ajout_nom.insert(0,"Chambre")

Button(frame_menu, text="Ajouter", bg="lightgray", command=cmd_ajouter_piece_principale).grid(row=0, column=2, padx=5, pady=2)

#frame pour message
msg_ajout = Label(frame_menu, text="", fg="red")
msg_ajout.grid(row=1, column=0, columnspan=3, pady=2)

# -- INITIALISATION AU LANCEMENT --
piece_defaut = N.ajouter_piece("Salon")
N.ajouter_eclairage(piece_defaut, "Lumière principale")
afficher_toutes_les_pieces()

# Gestion de l'étirement
ma_fenetre.grid_rowconfigure(0, weight=1)
ma_fenetre.grid_columnconfigure(0, weight=1)

# Lancement de la boucle
ma_fenetre.mainloop()