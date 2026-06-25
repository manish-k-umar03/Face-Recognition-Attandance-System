from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np

class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x900+0+0")
        self.root.title("Face Recognition System")
        self.root.config(bg="black")

        # ================== Top Image Section ==================
                # ================== MAIN BACKGROUND ==================
        main_frame = Frame(self.root, bg="#020617")
        main_frame.place(x=0, y=0, width=1530, height=800)

        # ================== HEADER ==================
        header = Frame(main_frame, bg="#0f172a")
        header.place(x=0, y=0, width=1530, height=80)

        title_lbl = Label(
            header,
            text="TRAIN DATA SET MODULE",
            font=("Segoe UI", 28, "bold"),
            bg="#0f172a",
            fg="#38bdf8"
        )
        title_lbl.pack(pady=15)

        # Accent line
        Frame(main_frame, bg="#38bdf8").place(x=0, y=80, width=1530, height=2)

        # ================== CENTER PANEL ==================
        center_frame = Frame(main_frame, bg="#020617")
        center_frame.place(relx=0.5, rely=0.5, anchor=CENTER, width=600, height=350)

        panel = Frame(center_frame, bg="#0f172a", bd=0)
        panel.place(relx=0.5, rely=0.5, anchor=CENTER, width=500, height=300)

        # Panel Title
        Label(
            panel,
            text="MODEL TRAINING",
            font=("Segoe UI", 22, "bold"),
            bg="#0f172a",
            fg="#38bdf8"
        ).pack(pady=20)

        # Status Label
        self.status_label = Label(
            panel,
            text="READY TO TRAIN DATASET",
            font=("Segoe UI", 13),
            bg="#0f172a",
            fg="#22c55e"
        )
        self.status_label.pack(pady=10)

        # ================== TRAIN BUTTON ==================
        train_btn = Button(
            panel,
            text="START TRAINING",
            command=self.train_classifier,
            cursor="hand2",
            font=("Segoe UI", 18, "bold"),
            bg="#38bdf8",
            fg="#020617",
            activebackground="#0ea5e9",
            activeforeground="#020617",
            bd=0
        )
        train_btn.pack(pady=30, ipadx=15, ipady=8)

        # ================== DECORATIVE CORNERS ==================
        def corner(x, y, w, h):
            Frame(main_frame, bg="#38bdf8").place(x=x, y=y, width=w, height=h)

        # Top-left
        corner(20, 100, 40, 2)
        corner(20, 100, 2, 40)

        # Top-right
        corner(1470, 100, 40, 2)
        corner(1508, 100, 2, 40)

        # Bottom-left
        corner(20, 760, 40, 2)
        corner(20, 720, 2, 40)

        # Bottom-right
        corner(1470, 760, 40, 2)
        corner(1508, 720, 2, 40)
        
        
    def train_classifier(self):
        data_dir = "data"
        # Get all image paths from the data folder
        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]
        
        faces = []
        ids = []
        
        for image in path:
            # Open image and convert to grayscale ('L')
            img = Image.open(image).convert('L')
            
            # FIXED: 'unit8' changed to 'uint8'
            imageNP = np.array(img, 'uint8')
            
            # Extract ID from filename (e.g., user.1.1.jpg -> captures '1')
            try:
                id = int(os.path.split(image)[1].split('.')[1])
                faces.append(imageNP)
                ids.append(id)
                
                # Show the frames being trained (optional)
                cv2.imshow("Training", imageNP)
                cv2.waitKey(1)
            except Exception:
                # This skips files that aren't formatted correctly (like .gitkeep or thumbs.db)
                continue

        # Convert IDs list to NumPy array
        ids = np.array(ids)

        # Train the classifier and save
        # Note: Ensure you have opencv-contrib-python installed
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write("classifier.xml")
        
        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Training datasets completed successfully!", parent=self.root)
            
            
        
        
        
        
        
        
        

if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()