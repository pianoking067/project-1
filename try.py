import sqlite3
import customtkinter as ctk
from tkinter import messagebox  # Import messagebox

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("300x200")

        self.name_entry = ctk.CTkEntry(self, placeholder_text="Enter name...")
        self.name_entry.pack(pady=20)

        self.btn = ctk.CTkButton(self, text="Save", command=self.save_data)
        self.btn.pack(pady=10)

    def save_data(self):
        name = self.name_entry.get().strip()

        # 1. Validation error box
        if not name:
            messagebox.showerror("Input Error", "Name field cannot be empty!")
            return

        # 2. Database error box using try-except
        try:
            conn = sqlite3.connect("app_database.db")
            cursor = conn.cursor()
            cursor.execute("INSERT INTO users (name) VALUES (?)", (name,))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Data saved successfully!")
        except sqlite3.Error as e:
            # Displays the exact SQL error in a popup
            messagebox.showerror("Database Error", f"Failed to save data:\n{e}")

if __name__ == "__main__":
    app = App()
    app.mainloop()
