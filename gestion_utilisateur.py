import tkinter as tk
from tkinter import ttk
import zeep
import json
import os
import subprocess
import sys

def lancer_script(chemin_script,id):
    if not os.path.exists(chemin_script):
        messagebox.showerror("Fichier introuvable", f"Impossible de trouver :\n{chemin_script}")
        return
    payload_json = json.dumps(id)
    subprocess.Popen([sys.executable, chemin_script, payload_json])

def affichage_detail(event):
    column_id=tree.identify_column(event.x)
    print(column_id)
    row_id=tree.identify_row(event.y)
    print(row_id)
    if(int(row_id[1:])>=1):
        if(column_id=="#5"):
            print("hello")
            lancer_script(SCRIPT_AFFICHER_EMPLOYEE,int(row_id[1:]))

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPT_AFFICHER_EMPLOYEE = os.path.join(BASE_DIR, "afficher_employee.py")
root = tk.Tk()
root.title("Gestion des utilisateurs")
root.geometry("820x480")
root.minsize(680, 400)

main_frame = ttk.Frame(root, padding=12)
main_frame.pack(fill=tk.BOTH, expand=True)

ttk.Label(
    main_frame,
    text="Affichage des employees",
    font=("Segoe UI", 15, "bold"),
).pack(anchor=tk.W, pady=(0, 8))

# Tableau des utilisateurs
table_frame = ttk.Frame(main_frame)
table_frame.pack(fill=tk.BOTH, expand=True)

columns = ("id", "nom", "prenom", "email", "afficher")
tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    selectmode="browse",
    height=10,
)

tree.heading("id", text="ID")
tree.heading("nom", text="Nom")
tree.heading("prenom", text="Prénom")
tree.heading("email", text="Email")
tree.heading("afficher", text="Afficher")

tree.column("id", width=55, anchor=tk.CENTER)
tree.column("nom", width=150)
tree.column("prenom", width=150)
tree.column("email", width=240)
tree.column("afficher", width=120, anchor=tk.CENTER)
client=zeep.Client("http://localhost:1001/employee?wsdl")
api=client.service
users=api.getEmployees()
for user in users:
        tree.insert(
            "",
         tk.END,
            values=(
                user["id"],
                user["nom"],
                user["prenom"],
                user["email"],
                "modifier/supprimer"
            )
        )
scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
tree.bind("<ButtonRelease-1>",affichage_detail)

# Boutons d'action
btn_fermer = ttk.Button(main_frame, text="Fermer")
btn_fermer.pack(side=tk.LEFT, padx=(0, 8))

btn_actualiser = ttk.Button(main_frame, text="Actualiser")
btn_actualiser.pack(side=tk.RIGHT)

root.mainloop()