import tkinter as mp3
import tkinter as tk

window = mp3.Tk()
window.title("Sign Up")
window.configure(bg="#041836")
window.geometry("580x620")
title = tk.Label(
    window, text="Nuke Stefania",
    font=("Times New Roman", 18, "italic"), fg="#121B27", bg="#e8eef7",
)
title.pack(pady=(15, 5))

card = tk.Frame(window, bg="white", relief="groove", bd=2)
card.pack(padx=20, pady=10, fill="x")

# --- grid() is used inside the card (a different container) ---
tk.Label(card, text="Time:", bg="white").grid(row=0, column=0, sticky="e", padx=8, pady=8)
name_entry = tk.Entry(card, width=22)
name_entry.grid(row=0, column=1, padx=8, pady=8)

tk.Label(card, text="Location:", bg="white").grid(row=1, column=0, sticky="e", padx=8, pady=8)
email_entry = tk.Entry(card, width=22)
email_entry.grid(row=1, column=1, padx=8, pady=8)

Finish = tk.Button(
    window, text="NUKE",
    font=("Times New Roman", 50, "bold"),
    bg="#2b6cb0", fg="white",
    activebackground="#1a4a80", activeforeground="white",
    cursor="hand2", padx=20, pady=4,
)
Finish.pack(pady=10)

window.mainloop()
