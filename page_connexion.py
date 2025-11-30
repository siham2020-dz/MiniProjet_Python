import tkinter as tk
from tkinter import messagebox
import subprocess

# ------------------------------
# Fenêtre principale
# ------------------------------
fen = tk.Tk()   # ✔️ CORRECT
fen.title("Connexion - Magasin Informatique")
fen.geometry("400x300")
fen.config(bg="#f2f2e9")

# ------------------------------
# Texte + champs
# ------------------------------
label_titre = tk.Label(fen,
                       text="Nom d'utilisateur (email ou admin)",
                       font=("Arial", 12, "bold"),
                       bg="#f2f2e9")
label_titre.pack(pady=10)

entry_identifiant = tk.Entry(fen, width=30)
entry_identifiant.pack(pady=5)

label_mdp = tk.Label(fen,
                     text="Mot de passe",
                     font=("Arial", 12, "bold"),
                     bg="#f2f2e9")
label_mdp.pack(pady=5)

entry_mdp = tk.Entry(fen, width=30, show="*")
entry_mdp.pack(pady=5)

# ------------------
# Bouton connexion 
# -----------------
btn_connexion = tk.Button(
    fen,
    text="Se connecter",
    width=15,
    bg="#b9ffb9",
    command=lambda: (
        (
            messagebox.showinfo("Connexion", "Connexion réussie !"),
           subprocess.Popen(["python", "menu_admin.py"]),
            fen.destroy()
        )
        if entry_identifiant.get() == "admin" and entry_mdp.get() == "1234"
        else messagebox.showerror("Erreur", "Identifiants incorrects !")
    )
)

btn_connexion.pack(pady=20)

# ---------------
# Bouton quitter
# ----------------
btn_quitter = tk.Button(fen, text="Quitter", width=15, command=fen.destroy)
btn_quitter.pack()

# -----------------
# Lancer Tkinter
# -----------------
fen.mainloop()
