import customtkinter as ctk
from tkinter import messagebox
from PIL import Image
import mysql.connector
import os
from main import Face_Recognition_System 

class Login_Window(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("M.D. Software Solution - Secure Login")
        self.geometry("500x700")
        self.resizable(False, False)

        # --- Main Container ---
        self.frame = ctk.CTkFrame(self, corner_radius=15)
        self.frame.pack(pady=30, padx=40, fill="both", expand=True)

        # --- Section 1: Logo ---
        logo_path = r"C:\Users\DHURV\Downloads\Face Recognition System\college_images\FullLogo.png"
        # Note: Check if your file extension is .jpg, .png or .jpeg and update above if needed
        
        try:
            if os.path.exists(logo_path):
                img = Image.open(logo_path)
                self.logo_photo = ctk.CTkImage(light_image=img, dark_image=img, size=(180, 180))
                self.logo_lbl = ctk.CTkLabel(self.frame, image=self.logo_photo, text="")
                self.logo_lbl.pack(pady=(30, 10))
            else:
                # Fallback if image path is incorrect
                self.logo_lbl = ctk.CTkLabel(self.frame, text="CUH", font=ctk.CTkFont(size=40, weight="bold"))
                self.logo_lbl.pack(pady=(30, 10))
        except Exception as e:
            print(f"Error loading logo: {e}")
            self.logo_lbl = ctk.CTkLabel(self.frame, text="CUH", font=ctk.CTkFont(size=40, weight="bold"))
            self.logo_lbl.pack(pady=(30, 10))

        self.title_lbl = ctk.CTkLabel(self.frame, text="USER LOGIN", font=ctk.CTkFont(size=22, weight="bold"))
        self.title_lbl.pack(pady=(0, 20))

        # --- Section 2: Input Fields ---
        self.user_entry = ctk.CTkEntry(self.frame, width=300, height=45, placeholder_text="Username")
        self.user_entry.pack(pady=10)

        self.pass_entry = ctk.CTkEntry(self.frame, width=300, height=45, placeholder_text="Password", show="*")
        self.pass_entry.pack(pady=10)

        # --- Section 3: Buttons ---
        self.login_btn = ctk.CTkButton(self.frame, text="LOGIN", width=300, height=45, 
                                        font=ctk.CTkFont(size=15, weight="bold"),
                                        command=self.login_logic)
        self.login_btn.pack(pady=30)

        self.footer = ctk.CTkLabel(self.frame, text="© M.D. Software Solution 2026", 
                                    font=("Arial", 11), text_color="gray")
        self.footer.pack(side="bottom", pady=20)

    def login_logic(self):
        username = self.user_entry.get()
        password = self.pass_entry.get()

        if username == "" or password == "":
            messagebox.showerror("Error", "Please fill in all fields")
            return

        try:
            conn = mysql.connector.connect(
                host="127.0.0.1",
                user="root",
                password="Manish@2003",
                database="facerecognition",
                use_pure=True
            )
            my_cursor = conn.cursor()
            
            query = "SELECT * FROM users WHERE username=%s AND password=%s"
            my_cursor.execute(query, (username, password))
            row = my_cursor.fetchone()

            if row:
                messagebox.showinfo("Success", f"Welcome, {username}!")
                self.destroy()
                self.open_main_system()
            else:
                messagebox.showerror("Invalid", "Username or Password incorrect")
            
            conn.close()

        except mysql.connector.Error as err:
            messagebox.showerror("Connection Error", f"Could not connect to database: {err}")

    def open_main_system(self):
        app = Face_Recognition_System()
        app.mainloop()

if __name__ == "__main__":
    login_app = Login_Window()
    login_app.mainloop()