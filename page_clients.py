import tkinter as tk
from tkinter import ttk

# Étape 1 : Créer la fenêtre
fen = tk.Tk()
fen.title("Clients")
fen.geometry("900x500")

# Étape 2 : Créer le tableau (Treeview)
colonnes = ["id", "nom", "prenom", "email", "telephone", "adresse"]
table = ttk.Treeview(fen, columns=colonnes, show="headings")

for col in colonnes:
    table.heading(col, text=col.capitalize())
    table.column(col, width=130)

table.pack(fill="both", expand=True, padx=10, pady=10)

# TODO ÉLÈVES :
# 1. Lire un fichier CSV/Excel et afficher les clients
# 2. Ajouter un bouton Actualiser
# 3. Ajouter un bouton Fermer

fen.mainloop()
