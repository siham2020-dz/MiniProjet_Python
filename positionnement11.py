import tkinter as tk

fen = tk.Tk()
fen.title("Position avec x et y")
fen.geometry("400x200")

# Bouton placé en haut à gauche
btn1 = tk.Button(fen, text="Gauche")
btn1.place(x=0, y=20)

# Bouton placé au centre (x et y en pixels)
btn2 = tk.Button(fen, text="Centre")
btn2.place(x=170, y=80)

# Bouton placé à droite
btn3 = tk.Button(fen, text="Droite")
btn3.place(x=300, y=150)
fen.mainloop()
