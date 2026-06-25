from tkinter import *
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk
import customtkinter as ctk
import mysql.connector
import cv2
import os


class Update_Photo:
    def __init__(self, root):
        self.root = root
        self.root.geometry("900x600+200+80")
        self.root.title("Update Student Photo")
        self.root.config(bg="#0f172a")

        self.student_id = StringVar()

        # ================= Title =================
        title_lbl = Label(
            self.root,
            text="UPDATE STUDENT PHOTO DATA",
            font=("Segoe UI", 24, "bold"),
            bg="#1e293b",
            fg="#38bdf8",
            pady=10
        )
        title_lbl.pack(fill=X)

        # ================= Main Frame =================
        main_frame = Frame(self.root, bg="#0f172a")
        main_frame.pack(fill=BOTH, expand=True, padx=20, pady=20)

        # Left Frame
        left_frame = Frame(main_frame, bg="#1e293b", bd=2, relief=RIDGE)
        left_frame.place(x=0, y=0, width=350, height=500)

        Label(
            left_frame,
            text="Student ID",
            font=("Segoe UI", 16, "bold"),
            bg="#1e293b",
            fg="white"
        ).place(x=20, y=40)

        Entry(
            left_frame,
            textvariable=self.student_id,
            font=("Segoe UI", 14),
            width=20
        ).place(x=20, y=80)

        Button(
            left_frame,
            text="Search Student",
            font=("Segoe UI", 12, "bold"),
            bg="#38bdf8",
            fg="black",
            command=self.search_student
        ).place(x=20, y=130, width=200, height=35)

        self.info_lbl = Label(
            left_frame,
            text="Student Details",
            font=("Segoe UI", 13),
            bg="#1e293b",
            fg="white",
            justify=LEFT
        )
        self.info_lbl.place(x=20, y=200)

        Button(
            left_frame,
            text="Update Photo",
            font=("Segoe UI", 13, "bold"),
            bg="green",
            fg="white",
            command=self.generate_dataset
        ).place(x=20, y=400, width=250, height=40)

        # Right Frame
        right_frame = Frame(main_frame, bg="#1e293b", bd=2, relief=RIDGE)
        right_frame.place(x=380, y=0, width=470, height=500)

        self.photo_lbl = Label(
            right_frame,
            text="Camera Preview",
            font=("Segoe UI", 20, "bold"),
            bg="#1e293b",
            fg="#38bdf8"
        )
        self.photo_lbl.pack(pady=200)

    # ================= Search Student =================
    def search_student(self):
        if self.student_id.get() == "":
            messagebox.showerror("Error", "Enter Student ID", parent=self.root)
            return

        try:
            conn = mysql.connector.connect(
                host="127.0.0.1",
                user="root",
                password="Manish@2003",
                database="facerecognition",
                use_pure=True
            )

            cursor = conn.cursor()
            cursor.execute(
                "SELECT Name, Roll, Dep FROM student WHERE Student_id=%s",
                (self.student_id.get(),)
            )

            row = cursor.fetchone()

            if row:
                self.info_lbl.config(
                    text=f"Name : {row[0]}\nRoll : {row[1]}\nDepartment : {row[2]}"
                )
            else:
                messagebox.showerror("Error", "Student Not Found", parent=self.root)

            conn.close()

        except Exception as e:
            messagebox.showerror("Database Error", str(e), parent=self.root)

    # ================= Generate New Photos =================
    def generate_dataset(self):
        if self.student_id.get() == "":
            messagebox.showerror("Error", "Enter Student ID First", parent=self.root)
            return

        try:
            face_classifier = cv2.CascadeClassifier(
                "haarcascade_frontalface_default.xml"
            )

            def face_cropped(img):
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                faces = face_classifier.detectMultiScale(gray, 1.3, 5)

                for (x, y, w, h) in faces:
                    return img[y:y+h, x:x+w]

            cap = cv2.VideoCapture(0)
            img_id = 0

            while True:
                ret, my_frame = cap.read()

                if face_cropped(my_frame) is not None:
                    img_id += 1
                    face = cv2.resize(face_cropped(my_frame), (450, 450))
                    face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)

                    file_name_path = "data/user." + str(self.student_id.get()) + "." + str(img_id) + ".jpg"

                    cv2.imwrite(file_name_path, face)

                    cv2.putText(
                        face,
                        str(img_id),
                        (50, 50),
                        cv2.FONT_HERSHEY_COMPLEX,
                        2,
                        (255, 255, 255),
                        2
                    )

                    cv2.imshow("Updating Photo Samples", face)

                if cv2.waitKey(1) == 13 or int(img_id) == 100:
                    break

            cap.release()
            cv2.destroyAllWindows()

            messagebox.showinfo(
                "Success",
                "Photo Samples Updated Successfully",
                parent=self.root
            )

        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self.root)


# ================= Run File =================
if __name__ == "__main__":
    root = Tk()
    obj = Update_Photo(root)
    root.mainloop()