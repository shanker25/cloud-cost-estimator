import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("600x400")
app.title("CustomTkinter Test")

label = ctk.CTkLabel(
    app,
    text="Hello Shanker!",
    font=("Arial", 24)
)
label.pack(pady=100)

app.mainloop()