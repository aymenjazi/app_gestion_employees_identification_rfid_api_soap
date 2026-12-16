import zeep
import tkinter as tk
from tkinter import ttk, messagebox
def ajouter_employee():
    nom = entry_nom.get()
    prenom = entry_prenom.get()
    email = entry_email.get()
    password = entry_password.get()
    tag = combo_tag.get()
    phone=entry_phone.get()
    if not nom or not prenom or not email or not password or not tag:
        messagebox.showwarning("Attention", "Veuillez remplir tous les champs.")
        return
    # Affichage des informations saisies
    print("Nom :", nom)
    print("Prénom :", prenom)
    print("Email :", email)
    print("Password :", password)
    print("Tag RFID :", tag)
    print("Phone :",phone)
    client=zeep.Client("http://localhost:1001/employee?wsdl")
    service=client.service
    response=service.insert({"nom":nom,"prenom":prenom,"email":email,"password":password,"tel":phone,"tag":tag})
    messagebox.showinfo(response)
    # Réinitialiser le formulaire
    entry_nom.delete(0, tk.END)
    entry_prenom.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_password.delete(0, tk.END)
    entry_phone.delete(0,tk.END)
    combo_tag.set("")
    c=zeep.Client("http://localhost:1002/tagRFID?wsdl")
    s=c.service
    tags_dispo=s.listerTagDispo()
    print(tags_dispo)
    tags=[]
    print(len(tags_dispo))
    for i in range(0,len(tags_dispo)):
        print("i= ",i)
        tags.append(tags_dispo[i]["tag"])
    combo_tag["values"]=tags
    
# Fenêtre principale
fenetre = tk.Tk()
fenetre.title("Gestion des employés")
fenetre.geometry("450x700")
fenetre.resizable(False, False)
fenetre.configure(bg="#F2F4F7")

# Titre
titre = tk.Label(
    fenetre,
    text="Ajouter un employé",
    font=("Arial", 20, "bold"),
    bg="#F2F4F7",
    fg="#263238"
)
titre.pack(pady=25)

# Conteneur du formulaire
formulaire = tk.Frame(fenetre, bg="white", padx=30, pady=25)
formulaire.pack(padx=25, fill="both", expand=True)

# Nom
tk.Label(formulaire, text="Nom de l'employé",
         bg="white", font=("Arial", 11)).pack(anchor="w")

entry_nom = tk.Entry(formulaire, font=("Arial", 11))
entry_nom.pack(fill="x", pady=(5, 15))

# Prénom
tk.Label(formulaire, text="Prénom",
         bg="white", font=("Arial", 11)).pack(anchor="w")

entry_prenom = tk.Entry(formulaire, font=("Arial", 11))
entry_prenom.pack(fill="x", pady=(5, 15))

# Email
tk.Label(formulaire, text="Email",
         bg="white", font=("Arial", 11)).pack(anchor="w")

entry_email = tk.Entry(formulaire, font=("Arial", 11))
entry_email.pack(fill="x", pady=(5, 15))

#phone
tk.Label(formulaire, text="Phone",
         bg="white", font=("Arial", 11)).pack(anchor="w")

entry_phone = tk.Entry(formulaire, font=("Arial", 11))
entry_phone.pack(fill="x", pady=(5, 15))

# Password
tk.Label(formulaire, text="Mot de passe",
         bg="white", font=("Arial", 11)).pack(anchor="w")

entry_password = tk.Entry(formulaire, show="*", font=("Arial", 11))
entry_password.pack(fill="x", pady=(5, 15))
client=zeep.Client("http://localhost:1002/tagRFID?wsdl")
service=client.service
tags_rfid_dispo=service.listerTagDispo()
print(tags_rfid_dispo)
tags_rfid=[]
print(len(tags_rfid_dispo))
for i in range(0,len(tags_rfid_dispo)):
    print("i= ",i)
    tags_rfid.append(tags_rfid_dispo[i]["tag"])
#Tag RFID
tk.Label(formulaire, text="Tag RFID",
        bg="white", font=("Arial", 11)).pack(anchor="w")

combo_tag = ttk.Combobox(
    formulaire,
    values=tags_rfid,
    state="readonly",
    font=("Arial", 11)
)
combo_tag.pack(fill="x", pady=(5, 20))

# Bouton Ajouter
btn_ajouter = tk.Button(
    formulaire,
    text="Ajouter l'employé",
    command=ajouter_employee,
    bg="#1976D2",
    fg="white",
    font=("Arial", 11, "bold"),
    relief="flat",
    cursor="hand2",
    pady=10
)
btn_ajouter.pack(fill="x", pady=10)

fenetre.mainloop()
