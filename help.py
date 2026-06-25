import customtkinter as ctk
from PIL import Image
import os
import webbrowser

class HelpDesk:
    def __init__(self, root):
        self.root = root
        self.root.title("Technical Support - M.D. Software Solution")
        self.root.geometry("900x800+300+50")
        
        # Ensure window is focused
        self.root.lift()
        self.root.focus_force()

        # --- Main Container ---
        self.main_container = ctk.CTkScrollableFrame(self.root, corner_radius=15, fg_color="transparent")
        self.main_container.pack(fill="both", expand=True, padx=20, pady=20)

        # --- Section 1: Header ---
        self.header_lbl = ctk.CTkLabel(self.main_container, text="HELP DESK & SUPPORT", 
                                        font=ctk.CTkFont(size=28, weight="bold"))
        self.header_lbl.pack(pady=(20, 5))
        
        self.sub_lbl = ctk.CTkLabel(self.main_container, text="How can our technical team assist you today?", 
                                     font=ctk.CTkFont(size=14), text_color="gray")
        self.sub_lbl.pack(pady=(0, 20))

        # --- Section 2: Contact Cards ---
        self.contact_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.contact_frame.pack(fill="x", pady=10)
        self.contact_frame.columnconfigure((0, 1), weight=1)

        # Email Support Card
        self.create_contact_card(self.contact_frame, "Email Support", "support@mdsoftware.com", "📧", 0, 0)
        # Tech Hotline Card
        self.create_contact_card(self.contact_frame, "Technical Hotline", "+91 98765-98983", "📞", 0, 1)

        # --- Section 3: Technical Team Information ---
        self.team_title = ctk.CTkLabel(self.main_container, text="ON-CALL TECHNICAL TEAM", 
                                        font=ctk.CTkFont(size=20, weight="bold"))
        self.team_title.pack(pady=(30, 15), anchor="w", padx=10)

        team_info = [
            ("System Admin", "Hardware & Camera Calibration", "Available: 9 AM - 6 PM"),
            ("Database Engineer", "MySQL Connectivity & Data Recovery", "Available: 24/7 (Emergency)"),
            ("AI Specialist", "Model Training & Accuracy Issues", "Available: 10 AM - 5 PM")
        ]

        for role, task, timing in team_info:
            card = ctk.CTkFrame(self.main_container, corner_radius=10, border_width=1)
            card.pack(fill="x", pady=5, padx=10)
            
            lbl_role = ctk.CTkLabel(card, text=role, font=("Arial", 16, "bold"), text_color="#3B8ED0")
            lbl_role.pack(side="left", padx=20, pady=15)
            
            lbl_task = ctk.CTkLabel(card, text=f"{task} | {timing}", font=("Arial", 12))
            lbl_task.pack(side="right", padx=20)

        # --- Section 4: Common Troubleshooting (Interactive) ---
        self.faq_title = ctk.CTkLabel(self.main_container, text="COMMON TROUBLESHOOTING", 
                                       font=ctk.CTkFont(size=20, weight="bold"))
        self.faq_title.pack(pady=(30, 15), anchor="w", padx=10)

        faqs = [
            ("Camera not opening?", "Ensure no other app (Zoom/Teams) is using the webcam and drivers are updated."),
            ("Database Error?", "Verify the XAMPP/MySQL service is running in the background."),
            ("Face not recognized?", "Ensure the 'Train Data' module has been run after adding new students.")
        ]

        for q, a in faqs:
            faq_box = ctk.CTkFrame(self.main_container, corner_radius=8, fg_color=("#EBEBEB", "#2B2B2B"))
            faq_box.pack(fill="x", pady=5, padx=10)
            
            ctk.CTkLabel(faq_box, text=f"Q: {q}", font=("Arial", 13, "bold")).pack(anchor="w", padx=15, pady=(10, 2))
            ctk.CTkLabel(faq_box, text=f"A: {a}", font=("Arial", 12), text_color="gray", wraplength=700).pack(anchor="w", padx=15, pady=(0, 10))

    def create_contact_card(self, parent, title, detail, icon, r, c):
        card = ctk.CTkFrame(parent, corner_radius=15, border_width=1)
        card.grid(row=r, column=c, padx=10, pady=10, sticky="nsew")
        
        ctk.CTkLabel(card, text=icon, font=("Arial", 30)).pack(pady=(15, 5))
        ctk.CTkLabel(card, text=title, font=("Arial", 16, "bold")).pack()
        ctk.CTkLabel(card, text=detail, font=("Arial", 13), text_color="#3B8ED0").pack(pady=(5, 15))