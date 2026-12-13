import customtkinter as ctk

# Appearance settings
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Create application window
app = ctk.CTk()

app.title("My First GUI")
app.geometry("600x400")

# Add a label
label = ctk.CTkLabel(
    app,
    text="Hello, Rudy!",
    font=("Arial", 24)
)

label.pack(pady=30)

# Run application
app.mainloop()
