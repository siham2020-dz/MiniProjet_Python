import tkinter as tk
from PIL import Image, ImageTk

# ==========================
#  VARIABLE GLOBALE IMAGE
# ==========================
IMAGE_TEST = None

def charger_image():
    global IMAGE_TEST
    try:
        img = Image.open("img.png")      # Chemin vers TON image
        img = img.resize((200, 200))         # Redimensionner
        IMAGE_TEST = ImageTk.PhotoImage(img) # Sauvegarde dans variable globale
        return IMAGE_TEST
    except Exception as e:
        print("Erreur chargement image :", e)
        return None

# ==========================
#  FENÊTRE TKINTER
# ==========================
fen = tk.Tk()
fen.title("Test image stable")
fen.geometry("400x400")

# Charger l'image
photo = charger_image()

# Vérifier si chargement correct
if photo:
    label = tk.Label(fen, image=photo)
    label.image = photo   # Sécurité supplémentaire
    label.pack(pady=20)
else:
    tk.Label(fen, text="Impossible de charger l'image").pack()

fen.mainloop()
