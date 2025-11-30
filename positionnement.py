import tkinter as tk

# ------------------------------
# Fenêtre principale
# ------------------------------
fen = tk.Tk()
fen.title("Positionnement des boutons")
fen.geometry("500x400")

# Titre
tk.Label(fen, text="Démonstration : pack / grid / place",
         font=("Arial", 16, "bold")).pack(pady=10)


# ======================================================
# 1) Méthode PACK : gauche / centre / droite
# ======================================================
frame_pack = tk.LabelFrame(fen, text="Méthode pack()")
frame_pack.pack(fill="x", padx=10, pady=10)

btn_g = tk.Button(frame_pack, text="Pack - Gauche")
btn_g.pack(side="left", padx=10)

btn_c = tk.Button(frame_pack, text="Pack - Centre")
btn_c.pack(pady=10)

btn_d = tk.Button(frame_pack, text="Pack - Droite")
btn_d.pack(side="right", padx=10)


# ======================================================
# 2) Méthode GRID : gauche / centre / droite
# ======================================================
frame_grid = tk.LabelFrame(fen, text="Méthode grid()")
frame_grid.pack(fill="x", padx=10, pady=10)

# Colonnes extensibles
frame_grid.columnconfigure(0, weight=1)
frame_grid.columnconfigure(1, weight=1)
frame_grid.columnconfigure(2, weight=1)

btn_g2 = tk.Button(frame_grid, text="Grid - Gauche")
btn_g2.grid(row=0, column=0, pady=10)

btn_c2 = tk.Button(frame_grid, text="Grid - Centre")
btn_c2.grid(row=0, column=1)

btn_d2 = tk.Button(frame_grid, text="Grid - Droite")
btn_d2.grid(row=0, column=2)


# ======================================================
# 3) Méthode PLACE : gauche / centre / droite
# ======================================================
frame_place = tk.LabelFrame(fen, text="Méthode place()")
frame_place.pack(fill="x", padx=10, pady=10, ipady=20)

btn_g3 = tk.Button(frame_place, text="Place - Gauche")
btn_g3.place(x=10, y=10)

btn_c3 = tk.Button(frame_place, text="Place - Centre")
btn_c3.place(relx=0.5, y=10, anchor="center")

btn_d3 = tk.Button(frame_place, text="Place - Droite")
btn_d3.place(relx=1.0, y=10, anchor="e", x=-10)


# ------------------------------
# Boucle Tkinter
# ------------------------------
fen.mainloop()

