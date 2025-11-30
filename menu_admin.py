import tkinter as tk
import subprocess

fen = tk.Tk()
fen.title("Espace Admin")
fen.geometry("400x350")
fen.config(bg="#f4f4dd")

tk.Label(fen,text="Bienvenue, administrateur",
         font=("Arial",16,"bold"), bg="#f4f4dd").pack(pady=10)

# bouton clients
tk.Button(fen, text="Visualiser clients",
          width=25, command=lambda: subprocess.Popen(["python","page_clients.py"])
          ).pack(pady=5)

tk.Button(fen, text="Produits (AJ/MOD/SUPP)",
          width=25, command=lambda: subprocess.Popen(["python","page_produits.py"])
          ).pack(pady=5)

tk.Button(fen, text="Commandes (val/ref/supp)",
          width=25, command=lambda: subprocess.Popen(["python","page_commandes.py"])
          ).pack(pady=5)

tk.Button(fen, text="Quitter", width=25,
          command=fen.destroy).pack(pady=20)

fen.mainloop()
