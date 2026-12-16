import zeep
import tkinter as tk
from tkinter import ttk
from datetime import datetime

def get_historique():
    client=zeep.Client("http://localhost:1003/showup?wsdl")
    service=client.service
    historique=service.lister_showups()
    return historique
# Fonction d'affichage de l'historique
def afficher_historique():

    #Supprimer les anciennes lignes
    for ligne in tableau.get_children():
        tableau.delete(ligne)

    # Ajouter les nouvelles données
    for entree in get_historique():
        tableau.insert(
            "",
            tk.END,
            values=(
                entree["id"],
                entree["emp"]["nom"],
                entree["emp"]["prenom"],
                entree["temps"]
            )
        )


# Fenêtre principale
fenetre = tk.Tk()
fenetre.title("Historique des entrées RFID")
fenetre.geometry("850x500")
fenetre.configure(bg="#F2F4F7")

# Titre
titre = tk.Label(
    fenetre,
    text="Historique des entrées des employés",
    font=("Arial", 19, "bold"),
    bg="#F2F4F7",
    fg="#263238"
)
titre.pack(pady=25)

# Conteneur du tableau
frame_tableau = tk.Frame(fenetre, bg="white")
frame_tableau.pack(padx=25, pady=10, fill="both", expand=True)

# Définition des colonnes
colonnes = (
    "historique",
    "nom",
    "prenom",
    "temps"
)

# Création du tableau
tableau = ttk.Treeview(
    frame_tableau,
    columns=colonnes,
    show="headings",
    height=12
)

# Titres des colonnes
tableau.heading("historique", text="Historique")
tableau.heading("nom", text="Nom de l'employé")
tableau.heading("prenom", text="Prénom de l'employé")
tableau.heading("temps", text="Temps d'entrée")

# Largeur des colonnes
tableau.column("historique", width=100, anchor="center")
tableau.column("nom", width=180, anchor="center")
tableau.column("prenom", width=180, anchor="center")
tableau.column("temps", width=250, anchor="center")

# Barre de défilement verticale
scrollbar = ttk.Scrollbar(
    frame_tableau,
    orient="vertical",
    command=tableau.yview
)

tableau.configure(yscrollcommand=scrollbar.set)

# Affichage
tableau.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Bouton actualiser
btn_actualiser = tk.Button(
    fenetre,
    text="Actualiser l'historique",
    command=afficher_historique,
    font=("Arial", 11, "bold"),
    bg="#1976D2",
    fg="white",
    relief="flat",
    cursor="hand2",
    padx=20,
    pady=10
)
btn_actualiser.pack(pady=15)

# Premier affichage
afficher_historique()

fenetre.mainloop()
