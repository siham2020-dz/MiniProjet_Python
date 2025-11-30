import tkinter as tk
from tkinter import ttk

fen = tk.Tk()
fen.title("Commandes")
fen.geometry("900x500")

cols = ["id", "id_client", "date", "produit", "quantite", "total", "statut"]
table = ttk.Treeview(fen, columns=cols, show="headings")

for c in cols:
    table.heading(c, text=c)
    table.column(c, width=120)

table.pack(fill="both", expand=True, padx=10, pady=10)

# TODO :
# 1. Ajouter un bouton "Valider"
# 2. Ajouter un bouton "Refuser"
# 3. Ajouter un bouton "Supprimer"

fen.mainloop()
