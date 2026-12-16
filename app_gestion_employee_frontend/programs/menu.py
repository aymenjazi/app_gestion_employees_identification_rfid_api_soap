import os
import subprocess
import sys
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Chemins des ressources et scripts
IMAGE_EMPLOYE = os.path.join(BASE_DIR, "../ressources", "Wlm_logo-ic.png")
IMAGE_AFFICHAGE = os.path.join(BASE_DIR, "../ressources", "user-account.jpg")
IMAGE_HISTORIQUE = os.path.join(BASE_DIR, "../ressources", "lhistoire.png")

SCRIPT_AJOUT_EMPLOYEE = os.path.join(BASE_DIR, "code_python_ajout_employee.py")
SCRIPT_GESTION = os.path.join(BASE_DIR, "gestion_utilisateur.py")
SCRIPT_HISTORIQUE = os.path.join(BASE_DIR, "code_python_affichage_historique.py")


def charger_icone(chemin_image, taille=(96, 96)):
    if not os.path.exists(chemin_image):
        return None
    img = Image.open(chemin_image).convert("RGBA")
    img = img.resize(taille, Image.LANCZOS)
    return ImageTk.PhotoImage(img)


def lancer_script(chemin_script):
    if not os.path.exists(chemin_script):
        messagebox.showerror("Fichier introuvable", f"Impossible de trouver :\n{chemin_script}")
        return
    subprocess.Popen([sys.executable, chemin_script])


def creer_carte_action(parent, photo, texte_label, callback):
    carte = tk.Frame(
        parent,
        bg="#ffffff",
        highlightbackground="#d0d7de",
        highlightthickness=1,
        padx=20,
        pady=20,
        cursor="hand2"
    )

    if photo is not None:
        lbl_img = tk.Label(carte, image=photo, bg="#ffffff", cursor="hand2")
        lbl_img.image = photo  # garde une référence contre le garbage collector
        fg_img_normal = "#1f2328"
    else:
        lbl_img = tk.Label(
            carte,
            text="[Image]",
            font=("Segoe UI", 10),
            bg="#ffffff",
            fg="#888888",
            cursor="hand2"
        )
        fg_img_normal = "#888888"

    lbl_img.pack(pady=(0, 12))
    lbl_img.bind("<Button-1>", lambda _e: callback())

    lbl_texte = tk.Label(
        carte,
        text=texte_label,
        font=("Segoe UI", 11, "bold"),
        bg="#ffffff",
        fg="#1f2328",
        wraplength=170,
        justify="center",
        cursor="hand2"
    )
    lbl_texte.pack()
    lbl_texte.bind("<Button-1>", lambda _e: callback())

    def on_enter(_event):
        carte.config(bg="#f0f6ff", highlightbackground="#0969da")
        lbl_img.config(bg="#f0f6ff", fg="#0969da" if photo is None else None)
        lbl_texte.config(bg="#f0f6ff", fg="#0969da")

    def on_leave(_event):
        carte.config(bg="#ffffff", highlightbackground="#d0d7de")
        lbl_img.config(bg="#ffffff", fg=fg_img_normal if photo is None else None)
        lbl_texte.config(bg="#ffffff", fg="#1f2328")

    for widget in (carte, lbl_img, lbl_texte):
        widget.bind("<Enter>", on_enter)
        widget.bind("<Leave>", on_leave)

    return carte


def main():
    fenetre = tk.Tk()
    fenetre.title("Menu Principal - Gestion & Présence")
    fenetre.geometry("760x480")
    fenetre.minsize(520, 260)
    fenetre.configure(bg="#f6f8fa")

    titre = tk.Label(
        fenetre,
        text="Menu Principal",
        font=("Segoe UI", 18, "bold"),
        bg="#f6f8fa",
        fg="#1f2328"
    )
    titre.pack(pady=(22, 18))

    conteneur = tk.Frame(fenetre, bg="#f6f8fa")
    conteneur.pack(expand=True, fill="both", padx=24, pady=(0, 24))

    # 3 colonnes de largeur égale qui s'adaptent au redimensionnement
    for col in range(3):
        conteneur.columnconfigure(col, weight=1, uniform="cartes")
    conteneur.rowconfigure(0, weight=1)

    photo_employe = charger_icone(IMAGE_EMPLOYE, (96, 96))
    photo_affichage = charger_icone(IMAGE_AFFICHAGE, (96, 96))
    photo_historique = charger_icone(IMAGE_HISTORIQUE, (96, 96))

    # Gauche : Ajout d'un employé
    carte_ajout = creer_carte_action(
        conteneur,
        photo_employe,
        "Ajout d'un employé",
        lambda: lancer_script(SCRIPT_AJOUT_EMPLOYEE)
    )
    carte_ajout.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

    # Milieu : Gestion de l'employé
    carte_gestion = creer_carte_action(
        conteneur,
        photo_affichage,
        "Gestion de l'employé",
        lambda: lancer_script(SCRIPT_GESTION)
    )
    carte_gestion.grid(row=0, column=1, sticky="nsew", padx=10)

    # Droite : Affichage de l'historique
    carte_historique = creer_carte_action(
        conteneur,
        photo_historique,
        "Affichage de l'historique",
        lambda: lancer_script(SCRIPT_HISTORIQUE)
    )
    carte_historique.grid(row=0, column=2, sticky="nsew", padx=(10, 0))

    fenetre.mainloop()


main()