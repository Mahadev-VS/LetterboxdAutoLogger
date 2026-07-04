import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


app = ctk.CTk()
app.title("🎬 Letterboxd Auto Logger")
app.geometry("1100x700")


# Configure layout
app.grid_columnconfigure(1, weight=1)
app.grid_rowconfigure(0, weight=1)


# ---------------- Sidebar ----------------
sidebar = ctk.CTkFrame(
    app,
    width=160,
    fg_color="#25231F",
    corner_radius=0
)
sidebar.grid(row=0, column=0, sticky="ns")

logo = ctk.CTkLabel(
    sidebar,
    text="🎬",
    font=("Segoe UI Emoji", 34)
)
logo.pack(pady=(35, 5))

title = ctk.CTkLabel(
    sidebar,
    text="Letterboxd\nAuto Logger",
    font=("Inter", 22, "bold"),
    justify="center",
    text_color="#F3EFE7"
)
title.pack(pady=(0, 30))
dashboard_btn = ctk.CTkButton(
    sidebar,
    text="🏠  Dashboard",
    fg_color="transparent",
    hover_color="#32302B",
    anchor="w",
    height=42
)
dashboard_btn.pack(fill="x", padx=12, pady=5)

import_btn = ctk.CTkButton(
    sidebar,
    text="📂  Import",
    fg_color="transparent",
    hover_color="#32302B",
    anchor="w",
    height=42
)
import_btn.pack(fill="x", padx=12, pady=5)

settings_btn = ctk.CTkButton(
    sidebar,
    text="⚙  Settings",
    fg_color="transparent",
    hover_color="#32302B",
    anchor="w",
    height=42
)
settings_btn.pack(fill="x", padx=12, pady=5)

about_btn = ctk.CTkButton(
    sidebar,
    text="ℹ  About",
    fg_color="transparent",
    hover_color="#32302B",
    anchor="w",
    height=42
)
about_btn.pack(fill="x", padx=12, pady=5)

version = ctk.CTkLabel(
    sidebar,
    text="v1.0.0",
    text_color="#9D968B",
    font=("Inter", 12)
)

version.pack(side="bottom", pady=20)

# ---------------- Main Area ----------------
main = ctk.CTkFrame(
    app,
    fg_color="#1F1E1B",
    corner_radius=18
)

main.grid(
    row=0,
    column=1,
    sticky="nsew",
    padx=25,
    pady=25
)
heading = ctk.CTkLabel(
    main,
    text="Dashboard",
    font=("Inter", 32, "bold"),
    text_color="#F3EFE7"
)
heading.pack(anchor="w", padx=25, pady=(20, 15))
# =========================
# Current Movie Card
# =========================

movie_card = ctk.CTkFrame(
    main,
    fg_color="#2C2925",
    corner_radius=18,
    height=140
)

movie_card.pack(fill="x", padx=25, pady=(0, 20))

movie_card.pack_propagate(False)

movie_title = ctk.CTkLabel(
    movie_card,
    text="Current Movie",
    font=("Inter", 18, "bold"),
    text_color="#F3EFE7"
)

movie_title.pack(anchor="nw", padx=20, pady=(18, 5))

movie_name = ctk.CTkLabel(
    movie_card,
    text="No movie loaded",
    font=("Inter", 24),
    text_color="#C5BEB4"
)

movie_name.pack(anchor="w", padx=20)
# =========================
# Top cards
# =========================

top_frame = ctk.CTkFrame(main, fg_color="transparent")
top_frame.pack(fill="x", padx=20, pady=10)

top_frame.grid_columnconfigure((0,1), weight=1)

movie_card = ctk.CTkFrame(top_frame, corner_radius=15)
movie_card.grid(row=0, column=0, padx=(0,10), sticky="nsew")

progress_card = ctk.CTkFrame(top_frame, corner_radius=15)
progress_card.grid(row=0, column=1, padx=(10,0), sticky="nsew")


app.mainloop()