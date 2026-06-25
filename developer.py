import customtkinter as ctk
from PIL import Image
import os

class Developer:
    def __init__(self, root):
        self.root = root
        self.root.title("Developer - M.D. Software Solution")
        self.root.geometry("950x850+300+50")
        
        self.root.lift()
        self.root.focus_force()

        # --- Main Scrollable Container ---
        # Using a scrollable frame for the whole page to fit more info
        self.main_container = ctk.CTkScrollableFrame(self.root, corner_radius=15, fg_color="transparent")
        self.main_container.pack(fill="both", expand=True, padx=10, pady=10)

        # --- Section 1: Company Logo & Branding ---
        logo_path = r"C:\Users\DHURV\Downloads\Face Recognition System\college_images\FullLogo.png"
        if os.path.exists(logo_path):
            img = Image.open(logo_path)
            self.logo_photo = ctk.CTkImage(light_image=img, dark_image=img, size=(320, 130))
            self.logo_lbl = ctk.CTkLabel(self.main_container, image=self.logo_photo, text="")
        else:
            self.logo_lbl = ctk.CTkLabel(self.main_container, text="M.D. SOFTWARE SOLUTION", font=("Arial", 32, "bold"))
        self.logo_lbl.pack(pady=(20, 5))

        self.slogan = ctk.CTkLabel(self.main_container, text="Defining the Future of AI & Automation", 
                                   font=("Arial", 16, "italic"), text_color="#3B8ED0")
        self.slogan.pack(pady=(0, 20))

        # --- Section 2: About the Company (New) ---
        self.about_frame = ctk.CTkFrame(self.main_container, corner_radius=15)
        self.about_frame.pack(fill="x", padx=30, pady=10)

        self.about_title = ctk.CTkLabel(self.about_frame, text="ABOUT M.D. SOFTWARE SOLUTION", 
                                        font=("Arial", 20, "bold"))
        self.about_title.pack(pady=(15, 10))

        about_text = ("M.D. Software Solution is a leading-edge technology firm specializing in "
                      "Computer Vision, Machine Learning, and Enterprise Resource Planning (ERP) systems. "
                      "Founded with a vision to automate security and attendance protocols, we provide "
                      "high-accuracy biometric solutions for educational institutions and corporate offices.")
        
        self.about_desc = ctk.CTkLabel(self.about_frame, text=about_text, font=("Arial", 13), 
                                       wraplength=800, justify="center")
        self.about_desc.pack(padx=20, pady=(0, 20))

        # --- Section 3: Core Services (New) ---
        self.services_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.services_frame.pack(fill="x", padx=30, pady=10)
        
        # Grid for Services
        self.services_frame.columnconfigure((0, 1, 2), weight=1)
        
        services = [
            ("AI Recognition", "Facial & Biometric Data Processing"),
            ("Custom Software", "Tailor-made Business Applications"),
            ("Cloud Integration", "Secure & Scalable Data Management")
        ]

        for i, (title, desc) in enumerate(services):
            s_card = ctk.CTkFrame(self.services_frame, corner_radius=10, border_width=1)
            s_card.grid(row=0, column=i, padx=5, pady=5, sticky="nsew")
            ctk.CTkLabel(s_card, text=title, font=("Arial", 14, "bold")).pack(pady=(10, 2))
            ctk.CTkLabel(s_card, text=desc, font=("Arial", 11), text_color="gray", wraplength=150).pack(pady=(0, 10))

        # --- Section 4: Team Members ---
        self.team_title = ctk.CTkLabel(self.main_container, text="OUR LEADERSHIP", font=("Arial", 22, "bold"))
        self.team_title.pack(pady=(30, 10))

        # CEO & CTO: Manish
        self.add_member(
            "Manish", 
            "Chief Executive Officer & CTO", 
            r"C:\Users\DHURV\Downloads\Face Recognition System\college_images\Manish_image.jpeg",
            "A visionary architect in Neural Networks and System Design. Manish leads the technical and strategic direction of the firm."
        )

        # Lead Developer: Devesh
        self.add_member(
            "Devesh", 
            "Lead Software Engineer", 
            r"C:\Users\DHURV\Downloads\Face Recognition System\college_images\Devesh_image.jpeg",
            "Specialist in Backend Optimization and Computer Vision APIs. Devesh ensures the robustness and speed of our core algorithms."
        )

        # --- Section 5: Footer / Contact (New) ---
        self.footer = ctk.CTkFrame(self.main_container, corner_radius=15, fg_color=("#DBDBDB", "#2B2B2B"))
        self.footer.pack(fill="x", padx=30, pady=30)

        footer_text = "📍 New Delhi, India | 📧 contact@mdsoftware.com | 🌐 www.mdsoftware.com"
        ctk.CTkLabel(self.footer, text=footer_text, font=("Arial", 12, "bold")).pack(pady=15)

    def add_member(self, name, role, img_path, bio):
        card = ctk.CTkFrame(self.main_container, corner_radius=15, border_width=1)
        card.pack(pady=10, fill="x", padx=30)

        if os.path.exists(img_path):
            p_img = Image.open(img_path)
            photo = ctk.CTkImage(light_image=p_img, dark_image=p_img, size=(120, 120))
            img_lbl = ctk.CTkLabel(card, image=photo, text="")
        else:
            img_lbl = ctk.CTkLabel(card, text="Profile\nPhoto", width=120, height=120, fg_color="#3B8ED0", corner_radius=10)
        
        img_lbl.pack(side="left", padx=20, pady=20)

        info_frame = ctk.CTkFrame(card, fg_color="transparent")
        info_frame.pack(side="left", fill="both", expand=True, padx=10)

        ctk.CTkLabel(info_frame, text=name, font=("Arial", 22, "bold")).pack(anchor="w", pady=(20, 0))
        ctk.CTkLabel(info_frame, text=role, font=("Arial", 15), text_color="#3B8ED0").pack(anchor="w")
        ctk.CTkLabel(info_frame, text=bio, font=("Arial", 13), text_color="gray", wraplength=550, justify="left").pack(anchor="w", pady=10)

if __name__ == "__main__":
    root = ctk.CTk()
    obj = Developer(root)
    root.mainloop()