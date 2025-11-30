import tkinter as tk
from tkinter import messagebox
import pandas as pd
from pathlib import Path

# --- Fichier Excel des produits ---
F_PRODUITS = Path("produits.xlsx")

# Charger ou créer le fichier
if not F_PRODUITS.exists():
    df = pd.DataFrame(columns=["id","libelle","categorie","prixHT","prixTTC","stock"])
    df.to_excel(F_PRODUITS, index=False)

fen = tk.Tk()
fen.title("Ajouter un produit")
fen.geometry("400x400")
fen.config(bg="#eef2e9")

# ----------------------------
#   TITRE
# ----------------------------
tk.Label(fen, text="Ajouter un produit",
         font=("Arial", 14, "bold"),
         bg="#eef2e9").pack(pady=10)

# ----------------------------
#   CHAMPS DE FORMULAIRE
# ----------------------------
frame = tk.Frame(fen, bg="#eef2e9")
frame.pack(pady=10)

tk.Label(frame, text="Nom :", bg="#eef2e9").grid(row=0, column=0, pady=5, sticky="e")
entry_nom = tk.Entry(frame, width=25)
entry_nom.grid(row=0, column=1, pady=5)

tk.Label(frame, text="Catégorie :", bg="#eef2e9").grid(row=1, column=0, pady=5, sticky="e")
entry_cat = tk.Entry(frame, width=25)
entry_cat.grid(row=1, column=1, pady=5)

tk.Label(frame, text="Prix HT :", bg="#eef2e9").grid(row=2, column=0, pady=5, sticky="e")
entry_ht = tk.Entry(frame, width=25)
entry_ht.grid(row=2, column=1, pady=5)

tk.Label(frame, text="Stock :", bg="#eef2e9").grid(row=3, column=0, pady=5, sticky="e")
entry_stock = tk.Entry(frame, width=25)
entry_stock.grid(row=3, column=1, pady=5)

# -------------
#   VALIDATION 
# ------------
btn_valider = tk.Button(
    fen,
    text="Enregistrer",
    width=15,
    bg="#b7ffb7",
    command=lambda: (
        (
            # Charger le fichier
            print(""),
            pd.concat([
                pd.read_excel(F_PRODUITS),
                pd.DataFrame([{
                    "id": (pd.read_excel(F_PRODUITS)["id"].max() + 1
                           if not pd.read_excel(F_PRODUITS).empty else 1),
                    "libelle": entry_nom.get(),
                    "categorie": entry_cat.get(),
                    "prixHT": float(entry_ht.get()),
                    "prixTTC": float(entry_ht.get()) * 1.2,
                    "stock": int(entry_stock.get())
                }])
            ]).to_excel(F_PRODUITS, index=False),
            messagebox.showinfo("OK", "Produit ajouté !"),
            fen.destroy()
        )
        if entry_nom.get() != "" and entry_stock.get() != ""
        else messagebox.showwarning("Erreur", "Nom et stock obligatoires !")
    )
)

btn_valider.pack(pady=20)

tk.Button(fen,
          text="Annuler",
          width=15,
          bg="#ffcccc",
          command=fen.destroy).pack()

fen.mainloop()
