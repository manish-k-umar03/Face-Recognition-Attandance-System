import tkinter as tk
import customtkinter as ctk
from PIL import Image, ImageTk
import os
from tkinter import messagebox

# --- IMPORT ALL YOUR CLASSES ---
from student import Student
from train import Train
from face_recognition import Face_recognition
from attendance import Attendance
from developer import Developer  # Importing your new Developer class
from help import HelpDesk

# Set appearance and theme
ctk.set_appearance_mode("dark")  
ctk.set_default_color_theme("blue") 

class Face_Recognition_System(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Face Recognition System Pro")
        self.geometry("1280x720")

        # --- Sidebar / Navigation ---
        self.sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar_frame.pack(side="left", fill="y")
        
        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="SMART ATTENDANCE", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.pack(pady=20, padx=20)

        # Main Features
        self.btn_student = self.create_sidebar_button("Student Details", self.student_details)
        self.btn_detect = self.create_sidebar_button("Face Detector", self.face_data)
        self.btn_train = self.create_sidebar_button("Train Data", self.train_data)
        self.btn_attendance = self.create_sidebar_button("Attendance", self.attend_data)
        
        # --- NEW BUTTONS SECTION ---
        # Help Desk Button
        self.btn_help = self.create_sidebar_button("Help Desk", self.help_desk)
        
        # Developer Button
        self.btn_dev = self.create_sidebar_button("Developer", self.developer_details)
        
        # Exit Button (Red Styling)
        self.btn_exit = ctk.CTkButton(self.sidebar_frame, text="Exit System", fg_color="#910000", 
                                      hover_color="#b30000", command=self.exit_system)
        self.btn_exit.pack(side="bottom", pady=20, padx=20, fill="x")

        # Theme Switcher
        self.appearance_mode_optionemenu = ctk.CTkOptionMenu(self.sidebar_frame, values=["Light", "Dark", "System"],
                                                                       command=self.change_appearance_mode_event)
        self.appearance_mode_optionemenu.pack(side="bottom", padx=20, pady=10)

        # --- Main Content Area ---
        self.main_frame = ctk.CTkFrame(self, corner_radius=15)
        self.main_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        # Header Image / Banner
        try:
            banner_img = Image.open(r"college_images/banner.jpg") 
            self.banner_photo = ctk.CTkImage(light_image=banner_img, dark_image=banner_img, size=(1000, 200))
            self.banner_lbl = ctk.CTkLabel(self.main_frame, image=self.banner_photo, text="")
            self.banner_lbl.pack(pady=10, padx=10)
        except:
            self.banner_lbl = ctk.CTkLabel(self.main_frame, text="Dashboard", font=ctk.CTkFont(size=30, weight="bold"))
            self.banner_lbl.pack(pady=40)

        # --- Dashboard Grid ---
        self.grid_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.grid_frame.pack(pady=20, padx=20, fill="both", expand=True)

        self.add_dashboard_card("Manage Students", "View and add student records", 0, 0, self.student_details)
        self.add_dashboard_card("System Training", "Optimize AI model accuracy", 0, 1, self.train_data)
        self.add_dashboard_card("Live Recognition", "Start the camera scanner", 1, 0, self.face_data)
        self.add_dashboard_card("Data Logs", "Open dataset directory", 1, 1, self.open_img)

    def create_sidebar_button(self, text, command):
        btn = ctk.CTkButton(self.sidebar_frame, text=text, command=command, corner_radius=10, height=40)
        btn.pack(pady=8, padx=20, fill="x")
        return btn

    def add_dashboard_card(self, title, desc, r, c, command):
        card = ctk.CTkFrame(self.grid_frame, corner_radius=15, border_width=1)
        card.grid(row=r, column=c, padx=15, pady=15, sticky="nsew")
        self.grid_frame.grid_columnconfigure((0, 1), weight=1)
        self.grid_frame.grid_rowconfigure((0, 1), weight=1)

        lbl_title = ctk.CTkLabel(card, text=title, font=ctk.CTkFont(size=18, weight="bold"))
        lbl_title.pack(pady=(20, 5))
        lbl_desc = ctk.CTkLabel(card, text=desc, font=ctk.CTkFont(size=12), text_color="gray")
        lbl_desc.pack(pady=5)
        btn = ctk.CTkButton(card, text="Open", width=100, command=command)
        btn.pack(pady=20)

    # --- LOGICAL REDIRECTION METHODS ---
    
    def setup_new_window(self):
        """Helper to create and focus a new top-level window"""
        new_win = ctk.CTkToplevel(self)
        new_win.lift()
        new_win.focus_force()
        new_win.grab_set()
        return new_win

    def student_details(self):
        self.app = Student(self.setup_new_window())

    def train_data(self):
        self.app = Train(self.setup_new_window())

    def face_data(self):
        self.app = Face_recognition(self.setup_new_window())

    def attend_data(self):
        self.app = Attendance(self.setup_new_window())

    def developer_details(self):
        # Launches the Developer class you created
        self.app = Developer(self.setup_new_window())

    def help_desk(self):
        # Using the helper we created earlier to ensure automatic focus
        self.app = HelpDesk(self.setup_new_window())
        
    def exit_system(self):
        if messagebox.askyesno("Exit", "Do you want to exit the system?"):
            self.destroy()

    def open_img(self):
        os.startfile("data")

    def change_appearance_mode_event(self, new_appearance_mode: str):
        ctk.set_appearance_mode(new_appearance_mode)
        
       

if __name__ == "__main__":
    app = Face_Recognition_System()
    app.mainloop()