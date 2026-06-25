from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np
from datetime import datetime

class Face_recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x700+0+0")
        self.root.title("Advanced AI Recognition System")
        self.root.config(bg="#020617")  # Deep Midnight Background

        # --- Advanced Header ---
        title_lbl = Label(
            self.root, 
            text="NEURAL IDENTITY VERIFICATION SYSTEM",
            font=("Segoe UI", 28, "bold"),
            bg="#1e293b", 
            fg="#38bdf8", 
            bd=0, 
            pady=10
        )
        title_lbl.place(x=0, y=0, width=1530, height=60)

        # Subtle accent line under header
        accent_line = Frame(self.root, bg="#38bdf8")
        accent_line.place(x=0, y=60, width=1530, height=2)

        # --- Main Image Section ---
       
        f_lbl = Label(self.root, bg="#020617", bd=0)

        f_lbl.place(x=0, y=62, width=1530, height=638)

        # --- Advanced Recognition Button ---
        btn_border = Frame(f_lbl, bg="#38bdf8", bd=0)
        btn_border.place(relx=0.5, rely=0.5, anchor=CENTER, width=404, height=64)

        train_btn = Button(
            btn_border, 
            text="INITIALIZE SMART SCAN", 
            command=self.face_recog,
            cursor="hand2", 
            font=("Segoe UI", 18, "bold"),
            bg="#0f172a", 
            fg="#38bdf8",
            activebackground="#38bdf8", 
            activeforeground="#0f172a",
            bd=0, 
            relief="flat"
        )
        train_btn.place(x=2, y=2, width=400, height=60)

        # --- Decorative HUD Elements ---
        def draw_corner(x, y, w, h):
            f = Frame(f_lbl, bg="#38bdf8")
            f.place(x=x, y=y, width=w, height=h)

        # Corner brackets for the "Scanner" feel
        draw_corner(20, 20, 40, 2)
        draw_corner(20, 20, 2, 40)      # Top Left
        draw_corner(1470, 20, 40, 2)
        draw_corner(1508, 20, 2, 40)    # Top Right
        draw_corner(20, 580, 40, 2)
        draw_corner(20, 542, 2, 40)     # Bottom Left
        draw_corner(1470, 580, 40, 2)
        draw_corner(1508, 580, 2, 40)   # Bottom Right

    # ========================== ATTENDANCE LOGIC =============================
    def mark_attendance(self, r, n, d):
        try:
            conn = mysql.connector.connect(
                host="127.0.0.1",
                user="root",
                password="Manish@2003",
                database="facerecognition",
                use_pure=True
            )
            my_cursor = conn.cursor()

            now = datetime.now()
            time_string = now.strftime("%H:%M:%S")
            date_string = now.strftime("%d/%m/%Y")

            attendance_id = f"{r}_{now.strftime('%d%m%y')}"

            query = "INSERT IGNORE INTO attendance (Attendance_id, Roll, Name, Department, Time, Date, Attendance_status) VALUES (%s, %s, %s, %s, %s, %s, %s)"
            values = (attendance_id, r, n, d, time_string, date_string, "Present")

            my_cursor.execute(query, values)
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"Error marking attendance: {e}")

    # ========================== FACE RECOGNITION =============================
    def face_recog(self):
        try:
            faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
            clf = cv2.face.LBPHFaceRecognizer_create()

            if not os.path.exists("classifier.xml"):
                messagebox.showerror("Error", "classifier.xml not found!", parent=self.root)
                return

            clf.read("classifier.xml")

            try:
                conn = mysql.connector.connect(
                    host="127.0.0.1",
                    user="root",
                    password="Manish@2003",
                    database="facerecognition",
                    use_pure=True
                )
                my_cursor = conn.cursor()
            except Exception as db_err:
                messagebox.showerror("Database Error", f"Connection failed: {db_err}", parent=self.root)
                return

            video_cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

            # Warm up the camera
            for i in range(20):
                video_cap.read()

            if not video_cap.isOpened():
                messagebox.showerror("Error", "Camera is busy or not found.", parent=self.root)
                conn.close()
                return

            while True:
                ret, img = video_cap.read()
                if ret:
                    gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                    features = faceCascade.detectMultiScale(gray_image, 1.1, 10)

                    for (x, y, w, h) in features:
                        # Cyan box for the face
                        cv2.rectangle(img, (x, y), (x + w, y + h), (248, 189, 56), 2)
                        id, predict = clf.predict(gray_image[y:y+h, x:x+w])
                        confidence = int((100 * (1 - predict / 300)))

                        if confidence > 77:
                            query = "SELECT Name, Roll, Dep FROM student WHERE Student_id=%s"
                            my_cursor.execute(query, (id,))
                            row = my_cursor.fetchone()

                            if row:
                                n, r, d = row[0], row[1], row[2]
                                # Show Name
                            cv2.putText(img, f"Name: {n}", (x, y-40),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

                             #Show Roll
                            cv2.putText(img, f"Roll: {r}", (x, y-15),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

                            self.mark_attendance(r, n, d)
                        else:
                            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 2)
                            cv2.putText(img, "UNKNOWN", (x, y-15), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

                    cv2.imshow("Biometric Identity Scanner", img)
                else:
                    break

                if cv2.waitKey(1) == 13:  # Enter key to exit
                    break

            video_cap.release()
            conn.close()
            cv2.destroyAllWindows()

        except Exception as es:
            messagebox.showerror("Error", f"Something went wrong: {str(es)}", parent=self.root)

if __name__ == "__main__":
    root = Tk()
    obj = Face_recognition(root)
    root.mainloop()