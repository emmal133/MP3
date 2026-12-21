import tkinter as tk

window = tk.Tk()
window.title("")
window.configure(bg="#e8eef7")
window.geometry("320x260")

# --- pack() is used for the window's own widgets ---
title = tk.Label(
    window, text="Songs",
    font=("Times New Roman", 18, "bold"), fg="#000000", bg="#e8eef7",
)
title.pack(pady=(15, 5))

card = tk.Frame(window, bg="white", relief="groove", bd=2)
card.pack(padx=20, pady=10, fill="x")

# --- grid() is used inside the card (a different container) ---
tk.Label(card, text="Teletubbies Theme Song", bg="white").grid(row=0, column=0, sticky="e", padx=8, pady=8)
name_entry = tk.Entry(card, width=22)
import pygame
pygame.mixer.init(frequency=16000)
pygame.mixer.music.load("Teletubbies Theme Song _ CBeebies.mp3")
pygame.mixer.music.play()
while pygame.mixer.music.get_busy() == True:
        continue

tk.Label(card, text="Masha and the Bear Russian Alphabet Song", bg="white").grid(row=1, column=0, sticky="e", padx=8, pady=8)
email_entry = tk.Entry(card, width=22)
import pygame
pygame.mixer.init(frequency=16000)
pygame.mixer.music.load("settings.mp3")
pygame.mixer.music.play()
while pygame.mixer.music.get_busy() == True:
        continue

tk.Label(card, text="Pickle & Peanut Outro", bg="white").grid(row=1, column=0, sticky="e", padx=8, pady=8)
text_entry = tk.Entry(card, width=22)
pygame.mixer.init(frequency=16000)
pygame.mixer.music.load("Pickle & Peanut Outro_Credits.mp3")
pygame.mixer.music.play()
while pygame.mixer.music.get_busy() == True:
        continue

window.mainloop()
