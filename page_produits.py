import tkinter as tk
from tkinter import ttk, messagebox

fen = tk.Tk()
fen.title("Produits / Stock")
fen.geometry("1000x550")

cols = ["id", "libelle", "categorie", "prixHT", "prixTTC", "stock"]
table = ttk.Treeview(fen, columns=cols, show="headings")

for c in cols:
    table.heading(c, text=c)
    table.column(c, width=150)

table.pack(fill="both", expand=True, padx=10, pady=10)

# =======================================================
# BOUTONS EN BAS DE PAGE (dont le NOUVEAU bouton VALIDER)
# ======================================================
frame_btn = tk.Frame(fen)
frame_btn.pack(pady=15)

# ---- Ajouter ----
btn_ajouter = tk.Button(frame_btn,
    text="Ajouter",
    width=12,
    bg="#b7ffb7",
    command=lambda: messagebox.showinfo("Ajouter", "Ouvrir la fenêtre d'ajout (à compléter)"))
btn_ajouter.grid(row=0, column=0, padx=10)

# ---- Modifier ----
btn_modifier = tk.Button(frame_btn,
    text="Modifier",
    width=12,
    bg="#ffe8a3",
    command=lambda: messagebox.showinfo("Modifier", "Sélectionner un produit pour modifier"))
btn_modifier.grid(row=0, column=1, padx=10)

# ---- Supprimer ----
btn_supprimer = tk.Button(frame_btn,
    text="Supprimer",
    width=12,
    bg="#ffb3b3",
    command=lambda: (
        table.delete(table.selection()[0])
        if table.selection()
        else messagebox.showwarning("Erreur", "Aucun produit sélectionné")
    ))
btn_supprimer.grid(row=0, column=2, padx=10)

# ---- Valider NOUVEAU (ce que tu veux) ----
btn_valider = tk.Button(frame_btn,
    text="Valider",
    width=12,
    bg="#b3d9ff",
    command=lambda: (
        messagebox.showinfo("Validation", "Vous avez validé la mise à jour du stock !\n(A compléter par l'élève)")
        if table.selection()
        else messagebox.showwarning("Erreur", "Sélectionnez un produit à valider")
    ))
btn_valider.grid(row=0, column=3, padx=10)

# ---- Fermer ----
btn_fermer = tk.Button(frame_btn,
    text="Fermer",
    width=12,
    bg="#ffe0b3",
    command=fen.destroy)
btn_fermer.grid(row=0, column=4, padx=10)

# ===================================================================

fen.mainloop()
