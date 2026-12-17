import zeep
import json
import tkinter as tk
from tkinter import ttk
import sys
from tkinter import messagebox

def modifier_employee():
    id=utilisateur["id"]
    nom=entry_nom.get()
    prenom=entry_prenom.get()
    email=entry_email.get()
    telephone=entry_telephone.get()
    tag_saisi=combo_tag.get()
    print("mmmmmmmmmmm "+tag_saisi)
    password=entry_password.get()
    if not nom or not prenom or not email or not telephone:
        messagebox.showwarning("Attention", "Veuillez remplir tous les champs.")
        return
    tag=utilisateur["tag"]["tag"]
    print("wiou "+tag)
    if(tag_saisi!=""):
        print("tag changé")
        tag=tag_saisi
        print(tag)
    user={"id":id,"nom":nom,"prenom":prenom,"email":email,"tel":telephone,"tag":tag,"password":password}
    print(user)
    cli=zeep.Client("http://localhost:1001/employee?wsdl")
    si=cli.service
    reponse=si.update(user)
    messagebox.showinfo(reponse)

def archiver_employee(id):
    cli=zeep.Client("http://localhost:1001/employee?wsdl")
    si=cli.service
    reponse=si.archiverEmployee(id)
    messagebox.showinfo(reponse)
    root1.destroy()

id=json.loads(sys.argv[1])
cli=zeep.Client("http://localhost:1001/employee?wsdl")
si=cli.service
utilisateur=si.getEmployeeByID(id)
root1=tk.Tk()
root1.title("affichage employee")
root1.geometry("700x500")
root1.minsize(180,180)
interface_detail=ttk.Frame(root1,padding=12)
interface_detail.pack(fill=tk.BOTH,expand=True)
ttk.Label(interface_detail,text="Affichage d'un employee en détail",font=("Segoe UI", 15, "bold")).pack(anchor=tk.W, pady=(0, 8))
form_frame = ttk.LabelFrame(interface_detail, text="Employee", padding=12)
form_frame.pack(fill=tk.X, pady=(12, 0))
ttk.Label(form_frame, text="Nom :").grid(sticky=tk.W, padx=(0, 6), pady=4)
entry_nom = ttk.Entry(form_frame)
entry_nom.insert(0,utilisateur["nom"])
entry_nom.grid(sticky=tk.EW, pady=4)
ttk.Label(form_frame, text="Prénom :").grid(sticky=tk.W, padx=(0, 6), pady=4)
entry_prenom = ttk.Entry(form_frame)
entry_prenom.insert(0,utilisateur["prenom"])
entry_prenom.grid(sticky=tk.EW, pady=4)
ttk.Label(form_frame, text="Email :").grid(sticky=tk.W, padx=(0, 6), pady=4)
entry_email = ttk.Entry(form_frame)
entry_email.insert(0,utilisateur["email"])
entry_email.grid(sticky=tk.EW, pady=4)
ttk.Label(form_frame, text="Telephone :").grid(sticky=tk.W, padx=(0, 6), pady=4)
entry_telephone = ttk.Entry(form_frame)
entry_telephone.insert(0,utilisateur["tel"])
entry_telephone.grid(sticky=tk.EW,pady=4)
ttk.Label(form_frame, text="Password").grid(sticky=tk.W, padx=(0, 6), pady=4)
entry_password = ttk.Entry(form_frame,font=("Arial", 11))
entry_password.insert(0,utilisateur["password"])
entry_password.grid(sticky=tk.EW,pady=4)
cli=zeep.Client("http://localhost:1002/tagRFID?wsdl")
si=cli.service
tags_rfid_data=si.listerTagDispo()
tags_rfid=[]
for tag in tags_rfid_data:
    tags_rfid.append(tag["tag"])
ttk.Label(form_frame, text="Tag RFID  de l'employee est: "+utilisateur["tag"]["tag"]).grid(sticky=tk.W, padx=(0, 6), pady=4)
ttk.Label(form_frame, text="Tag RFID :").grid(sticky=tk.W, padx=(0, 6), pady=4)
combo_tag = ttk.Combobox(
    form_frame,
    values=tags_rfid,
    state="readonly",
    font=("Arial", 11)
)
combo_tag.grid(sticky=tk.EW, pady=(5, 20))
btn_modifier = ttk.Button(interface_detail, text="Modifier l'employee",command=modifier_employee)
btn_modifier.pack(side=tk.LEFT, padx=(0, 8))
btn_supprimer = ttk.Button(interface_detail, text="Supprimer",command=lambda:archiver_employee(utilisateur["id"]))
btn_supprimer.pack(side=tk.LEFT, padx=(0, 8))
root1.mainloop()