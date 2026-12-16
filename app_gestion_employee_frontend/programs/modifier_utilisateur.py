import tkinter as tk
from tkinter import messagebox, ttk

root = tk.Tk()
root.title("Détails et modification de l'utilisateur")
root.geometry("460x360")
root.minsize(380, 320)

main_frame = ttk.Frame(root, padding=16)
main_frame.pack(fill=tk.BOTH, expand=True)

ttk.Label(
    main_frame,
    text="Détails de l'utilisateur",
    font=("Segoe UI", 14, "bold"),
).grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 14))

# ID (lecture seule)
ttk.Label(main_frame, text="ID :").grid(row=1, column=0, sticky=tk.W, padx=(0, 10), pady=6)
entry_id = ttk.Entry(main_frame)
entry_id.grid(row=1, column=1, sticky=tk.EW, pady=6)
entry_id.state(["readonly"])

# Nom
ttk.Label(main_frame, text="Nom :").grid(row=2, column=0, sticky=tk.W, padx=(0, 10), pady=6)
entry_nom = ttk.Entry(main_frame)
entry_nom.grid(row=2, column=1, sticky=tk.EW, pady=6)

# Prénom
ttk.Label(main_frame, text="Prénom :").grid(row=3, column=0, sticky=tk.W, padx=(0, 10), pady=6)
entry_prenom = ttk.Entry(main_frame)
entry_prenom.grid(row=3, column=1, sticky=tk.EW, pady=6)

# Email
ttk.Label(main_frame, text="Email :").grid(row=4, column=0, sticky=tk.W, padx=(0, 10), pady=6)
entry_email = ttk.Entry(main_frame)
entry_email.grid(row=4, column=1, sticky=tk.EW, pady=6)

# Téléphone
ttk.Label(main_frame, text="Téléphone :").grid(row=5, column=0, sticky=tk.W, padx=(0, 10), pady=6)
entry_telephone = ttk.Entry(main_frame)
entry_telephone.grid(row=5, column=1, sticky=tk.EW, pady=6)

# Rôle
ttk.Label(main_frame, text="Rôle :").grid(row=6, column=0, sticky=tk.W, padx=(0, 10), pady=6)
combo_role = ttk.Combobox(
    main_frame,
    values=["ROLE_USER", "ROLE_ADMIN"],
    state="readonly",
)
combo_role.grid(row=6, column=1, sticky=tk.EW, pady=6)

main_frame.columnconfigure(1, weight=1)

# Boutons
btn_frame = ttk.Frame(main_frame)
btn_frame.grid(row=7, column=0, columnspan=2, sticky=tk.EW, pady=(16, 0))

btn_enregistrer = ttk.Button(btn_frame, text="Enregistrer les modifications")
btn_enregistrer.pack(side=tk.LEFT)

btn_reinitialiser = ttk.Button(btn_frame, text="Réinitialiser")
btn_reinitialiser.pack(side=tk.LEFT, padx=(8, 0))


def charger_utilisateur(user: dict):
    """Remplit les champs avec les données d'un utilisateur."""
    entry_id.state(["!readonly"])
    entry_id.delete(0, tk.END)
    entry_id.insert(0, str(user.get("id", "")))
    entry_id.state(["readonly"])

    entry_nom.delete(0, tk.END)
    entry_nom.insert(0, user.get("nom", ""))

    entry_prenom.delete(0, tk.END)
    entry_prenom.insert(0, user.get("prenom", ""))

    entry_email.delete(0, tk.END)
    entry_email.insert(0, user.get("email", ""))

    entry_telephone.delete(0, tk.END)
    entry_telephone.insert(0, user.get("telephone", ""))

    combo_role.set(user.get("role", "ROLE_USER"))


def recuperer_modifications() -> dict | None:
    """Récupère et valide les valeurs modifiées."""
    nom = entry_nom.get().strip()
    prenom = entry_prenom.get().strip()
    email = entry_email.get().strip()
    telephone = entry_telephone.get().strip()
    role = combo_role.get().strip()

    if not nom or not prenom or not email:
        messagebox.showwarning("Champs obligatoires", "Nom, prénom et email sont requis.")
        return None

    return {
        "id": entry_id.get().strip(),
        "nom": nom,
        "prenom": prenom,
        "email": email,
        "telephone": telephone,
        "role": role,
    }


# Exemple de données initiales pour tester l'affichage
utilisateur_exemple = {
    "id": 1,
    "nom": "Jazi",
    "prenom": "Aymen",
    "email": "aymen@example.com",
    "telephone": "20123456",
    "role": "ROLE_USER",
}
charger_utilisateur(utilisateur_exemple)

btn_enregistrer.configure(
    command=lambda: print("Données à envoyer :", recuperer_modifications())
)
btn_reinitialiser.configure(
    command=lambda: charger_utilisateur(utilisateur_exemple)
)

root.mainloop()