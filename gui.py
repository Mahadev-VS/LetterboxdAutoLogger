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
sidebar = ctk.CTkFrame(app, width=220, corner_radius=0)
sidebar.grid(row=0, column=0, sticky="ns")

title = ctk.CTkLabel(
    sidebar,
    text="🎬\nLetterboxd\nAuto Logger",
    font=("Segoe UI", 24, "bold")
)
title.pack(pady=40)


# ---------------- Main Area ----------------
main = ctk.CTkFrame(app)
main.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

heading = ctk.CTkLabel(
    main,
    text="Dashboard",
    font=("Segoe UI", 30, "bold")
)
heading.pack(anchor="w", padx=20, pady=(20, 10))


app.mainloop()