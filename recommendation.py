import tkinter as tk
from tkinter import ttk, messagebox
import random

# ------------------ DATA ------------------ #
movies = [
    {"title": "3 Idiots", "genres": ["Comedy", "Drama"]},
    {"title": "Andhadhun", "genres": ["Thriller", "Crime"]},
    {"title": "Dangal", "genres": ["Drama", "Action"]},
    {"title": "Bhool Bhulaiyaa", "genres": ["Comedy", "Horror"]},
    {"title": "Hera Pheri", "genres": ["Comedy"]},
    {"title": "Drishyam", "genres": ["Thriller", "Crime"]},
    {"title": "ZNMD", "genres": ["Comedy", "Drama"]},
    {"title": "War", "genres": ["Action", "Thriller"]},
    {"title": "PK", "genres": ["Comedy", "Drama"]},
    {"title": "Stree", "genres": ["Comedy", "Horror"]},
    {"title": "Krrish", "genres": ["Sci-Fi", "Action"]},
    {"title": "Queen", "genres": ["Comedy", "Drama"]},
    {"title": "Article 15", "genres": ["Crime", "Drama"]},
    {"title": "Welcome", "genres": ["Comedy"]},
    {"title": "Special 26", "genres": ["Crime", "Thriller"]},
]

all_genres = sorted({g for m in movies for g in m["genres"]})

# ------------------ RECOMMENDER ------------------ #
def recommend_one_genre(genre):
    matched = [m["title"] for m in movies if genre in m["genres"]]

    # Ensure at least 5 recommendations
    if len(matched) < 5:
        others = [m["title"] for m in movies if m["title"] not in matched]
        random.shuffle(others)
        matched.extend(others[: 5 - len(matched)])

    random.shuffle(matched)
    return matched[:5]


# ------------------ UI ------------------ #
root = tk.Tk()
root.title("Indian Movie Recommender")
root.geometry("520x540")
root.configure(bg="#f1f5f9")

style = ttk.Style()
style.theme_use("clam")

# Bright theme styles
style.configure("TFrame", background="#f1f5f9")
style.configure("TLabel",
                background="#f1f5f9",
                foreground="#0f172a",
                font=("Segoe UI", 11))

style.configure("Header.TLabel",
                font=("Segoe UI", 18, "bold"),
                foreground="#2563eb")

style.configure("TRadiobutton",
                background="#f1f5f9",
                font=("Segoe UI", 11))

# Modern button style
style.configure(
    "Modern.TButton",
    font=("Segoe UI", 11, "bold"),
    padding=12,
    borderwidth=0,
    background="#3b82f6",
    foreground="white"
)

style.map("Modern.TButton",
          background=[("active", "#2563eb")],
          relief=[("pressed", "flat")])


# ------------------ HEADER ------------------ #
ttk.Label(root, text="🎬 Indian Movie Recommender",
          style="Header.TLabel").pack(pady=20)

ttk.Label(root, text="Choose ONE genre").pack()

# ------------------ RADIO GENRE CARD ------------------ #
card = ttk.Frame(root)
card.pack(pady=15)

selected_genre = tk.StringVar()

for g in all_genres:
    ttk.Radiobutton(
        card,
        text=g,
        value=g,
        variable=selected_genre
    ).pack(anchor="w", padx=40, pady=4)

# ------------------ ACTION ------------------ #
def get_recommendations():
    genre = selected_genre.get()

    if not genre:
        messagebox.showwarning("Select Genre", "Please select one genre")
        return

    recs = recommend_one_genre(genre)

    result_box.delete(*result_box.get_children())

    for r in recs:
        result_box.insert("", "end", values=(r,))


ttk.Button(root,
           text="Recommend Movies",
           style="Modern.TButton",
           command=get_recommendations).pack(pady=15)

# ------------------ RESULT TABLE ------------------ #
ttk.Label(root, text="Recommended Movies").pack()

result_box = ttk.Treeview(root, columns=("Movie",),
                          show="headings", height=8)

result_box.heading("Movie", text="Top 5 Indian Movies")
result_box.column("Movie", width=420, anchor="center")
result_box.pack(pady=10)

root.mainloop()
