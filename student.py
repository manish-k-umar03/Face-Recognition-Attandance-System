from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
from update_photo import Update_Photo


class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x900+0+0")
        self.root.title("Face Recognition System")

        # ================= Variables =================
        self.var_dep = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_semester = StringVar()
        self.var_std_id = StringVar()
        self.var_std_name = StringVar()
        self.var_div = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_email = StringVar()
        self.var_phone = StringVar()
        self.var_address = StringVar()
        self.var_teacher = StringVar()
        self.var_radio1 = StringVar()

        # ================= Top Images =================
        img = Image.open(r"C:\Users\DHURV\Downloads\Face Recognition System\college_images\face-recognition.png")
        img = img.resize((500, 130))
        self.photoimg = ImageTk.PhotoImage(img)
        Label(self.root, image=self.photoimg).place(x=0, y=0, width=450, height=130)

        img1 = Image.open(r"C:\Users\DHURV\Downloads\Face Recognition System\college_images\smart-attendance.jpg")
        img1 = img1.resize((500, 130))
        self.photoimg1 = ImageTk.PhotoImage(img1)
        Label(self.root, image=self.photoimg1).place(x=450, y=0, width=500, height=130)

        img2 = Image.open(r"C:\Users\DHURV\Downloads\Face Recognition System\college_images\image_student.jpg")
        img2 = img2.resize((500, 130))
        self.photoimg2 = ImageTk.PhotoImage(img2)
        Label(self.root, image=self.photoimg2).place(x=900, y=0, width=500, height=130)

        # ================= Title =================
        Label(self.root, text="STUDENT MANAGEMENT SYSTEM",
              font=("times new roman", 35, "bold"),
              bg="white", fg="dark green").place(x=0, y=130, width=1530, height=45)

        # ================= Main Frame =================
        main_frame = Frame(self.root, bd=2)
        main_frame.place(x=0, y=175, width=1500, height=700)

        # ================= Left Frame =================
        Left_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE,
                                text="Student Details",
                                font=("times new roman", 12, "bold"))
        Left_frame.place(x=10, y=10, width=680, height=650)

        # ================= Current Course =================
        course_frame = LabelFrame(Left_frame, bd=2, bg="white", relief=RIDGE,
                                  text="Current Course",
                                  font=("times new roman", 12, "bold"))
        course_frame.place(x=5, y=10, width=670, height=110)

        Label(course_frame, text="Department",
              font=("times new roman", 12, "bold"),
              bg="white").grid(row=0, column=0, padx=10, pady=10)

        dep_combo = ttk.Combobox(course_frame, textvariable=self.var_dep,
                                 width=17, state="readonly")
        dep_combo["values"] = ("Select Department", "CSE", "CS&IT", "Civil",
                               "Electrical", "Mechanical")
        dep_combo.current(0)
        dep_combo.grid(row=0, column=1, padx=2, pady=10)

        Label(course_frame, text="Course",
              font=("times new roman", 12, "bold"),
              bg="white").grid(row=0, column=2, padx=10, pady=10)

        course_combo = ttk.Combobox(course_frame, textvariable=self.var_course,
                                    width=17, state="readonly")
        course_combo["values"] = ("Select Course", "MCA", "Btech",
                                  "BE", "MSC", "Mtech")
        course_combo.current(0)
        course_combo.grid(row=0, column=3, padx=2, pady=10)

        Label(course_frame, text="Year",
              font=("times new roman", 12, "bold"),
              bg="white").grid(row=1, column=0, padx=10, pady=10)

        year_combo = ttk.Combobox(course_frame, textvariable=self.var_year,
                                  width=17, state="readonly")
        year_combo["values"] = ("Select Year", "First", "Second",
                                "Third", "Fourth")
        year_combo.current(0)
        year_combo.grid(row=1, column=1, padx=2, pady=10)

        Label(course_frame, text="Semester",
              font=("times new roman", 12, "bold"),
              bg="white").grid(row=1, column=2, padx=10, pady=10)

        sem_combo = ttk.Combobox(course_frame, textvariable=self.var_semester,
                                 width=17, state="readonly")
        sem_combo["values"] = ("Select Semester", "Sem1", "Sem2",
                               "Sem3", "Sem4","Sem5","Sem6","Sem7","Sem8" )
        sem_combo.current(0)
        sem_combo.grid(row=1, column=3, padx=2, pady=10)

        # ================= Class Student Info =================
        class_student_frame = LabelFrame(Left_frame, bd=2, bg="white",
                                         relief=RIDGE,
                                         text="Class Student Information",
                                         font=("times new roman", 12, "bold"))
        class_student_frame.place(x=5, y=130, width=670, height=300)

        # Row 0
        Label(class_student_frame, text="StudentID:",
              font=("times new roman", 12, "bold"),
              bg="white").grid(row=0, column=0, padx=10, pady=5, sticky=W)

        ttk.Entry(class_student_frame, textvariable=self.var_std_id,
                  width=20).grid(row=0, column=1, padx=10, pady=5)

        Label(class_student_frame, text="Student Name:",
              font=("times new roman", 12, "bold"),
              bg="white").grid(row=0, column=2, padx=10, pady=5, sticky=W)

        ttk.Entry(class_student_frame, textvariable=self.var_std_name,
                  width=20).grid(row=0, column=3, padx=10, pady=5)

        # Row 1
        Label(class_student_frame, text="Class Division:",
              font=("times new roman", 12, "bold"),
              bg="white").grid(row=1, column=0, padx=10, pady=5, sticky=W)

        ttk.Entry(class_student_frame, textvariable=self.var_div,
                  width=20).grid(row=1, column=1, padx=10, pady=5)

        Label(class_student_frame, text="Roll No:",
              font=("times new roman", 12, "bold"),
              bg="white").grid(row=1, column=2, padx=10, pady=5, sticky=W)

        ttk.Entry(class_student_frame, textvariable=self.var_roll,
                  width=20).grid(row=1, column=3, padx=10, pady=5)

        # Row 2
        Label(class_student_frame, text="Gender:",
              font=("times new roman", 12, "bold"),
              bg="white").grid(row=2, column=0, padx=10, pady=5, sticky=W)

        gender_combo = ttk.Combobox(class_student_frame,
                                    textvariable=self.var_gender,
                                    width=18, state="readonly")
        gender_combo["values"] = ("Select", "Male", "Female", "Other")
        gender_combo.current(0)
        gender_combo.grid(row=2, column=1, padx=10, pady=5)

        Label(class_student_frame, text="DOB:",
              font=("times new roman", 12, "bold"),
              bg="white").grid(row=2, column=2, padx=10, pady=5, sticky=W)

        ttk.Entry(class_student_frame, textvariable=self.var_dob,
                  width=20).grid(row=2, column=3, padx=10, pady=5)

        # Row 3
        Label(class_student_frame, text="Email:",
              font=("times new roman", 12, "bold"),
              bg="white").grid(row=3, column=0, padx=10, pady=5, sticky=W)

        ttk.Entry(class_student_frame, textvariable=self.var_email,
                  width=20).grid(row=3, column=1, padx=10, pady=5)

        Label(class_student_frame, text="Phone No:",
              font=("times new roman", 12, "bold"),
              bg="white").grid(row=3, column=2, padx=10, pady=5, sticky=W)

        ttk.Entry(class_student_frame, textvariable=self.var_phone,
                  width=20).grid(row=3, column=3, padx=10, pady=5)

        # Row 4
        Label(class_student_frame, text="Address:",
              font=("times new roman", 12, "bold"),
              bg="white").grid(row=4, column=0, padx=10, pady=5, sticky=W)

        ttk.Entry(class_student_frame, textvariable=self.var_address,
                  width=20).grid(row=4, column=1, padx=10, pady=5)

        Label(class_student_frame, text="Teacher Name:",
              font=("times new roman", 12, "bold"),
              bg="white").grid(row=4, column=2, padx=10, pady=5, sticky=W)

        ttk.Entry(class_student_frame, textvariable=self.var_teacher,
                  width=20).grid(row=4, column=3, padx=10, pady=5)

        # Radio Buttons
        ttk.Radiobutton(class_student_frame, text="Take Photo Sample",
                        variable=self.var_radio1,
                        value="Yes").grid(row=5, column=0, padx=10, pady=10)

        ttk.Radiobutton(class_student_frame, text="No Photo Sample",
                        variable=self.var_radio1,
                        value="No").grid(row=5, column=1, padx=10, pady=10)

        # ================= Buttons =================
        # Buttons Frame
        btn_frame = Frame(Left_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=5, y=400, width=670, height=35)

        Button(btn_frame, text="Save",command=self.add_data,width=15,
               font=("times new roman", 12, "bold"),
               bg="blue", fg="white").grid(row=0, column=0)

        Button(btn_frame, text="Update",command=self.update_data, width=15,
               font=("times new roman", 12, "bold"),
               bg="blue", fg="white").grid(row=0, column=1)

        Button(btn_frame, text="Delete",command=self.delete_data, width=15,
               font=("times new roman", 12, "bold"),
               bg="blue", fg="white").grid(row=0, column=2)

        Button(btn_frame, text="Reset",command=self.reset_data, width=15,
               font=("times new roman", 12, "bold"),
               bg="blue", fg="white").grid(row=0, column=3)

        # Photo Sample Buttons
        btn_frame1 = Frame(Left_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame1.place(x=5, y=440, width=670, height=35)

        Button(btn_frame1, text="Take Photo Sample",command=self.generate_dataset, width=30,
               font=("times new roman", 12, "bold"),
               bg="blue", fg="white").grid(row=0, column=0)

        Button(btn_frame1, text="Update Photo Sample", width=30,command=self.update_photo_window,
               font=("times new roman", 12, "bold"),
               bg="blue", fg="white").grid(row=0, column=1)

        # ================= Right Frame =================
        RIGHT_frame = LabelFrame(main_frame, bd=2, bg="white",
                                 relief=RIDGE,
                                 text="Student Details",
                                 font=("times new roman", 12, "bold"))
        RIGHT_frame.place(x=700, y=10, width=650, height=500)

        # Search Frame
        Search_frame = LabelFrame(RIGHT_frame, bd=2, bg="white",
                                  relief=RIDGE,
                                  text="Search System",
                                  font=("times new roman", 12, "bold"))
        Search_frame.place(x=5, y=5, width=635, height=70)

        Label(Search_frame, text="Search By:",
              font=("times new roman", 12, "bold"),
              bg="red", fg="white").grid(row=0, column=0, padx=10, pady=5)

        search_combo = ttk.Combobox(Search_frame, width=15,
                                    state="readonly")
        search_combo["values"] = ("Select", "Roll No", "Phone No")
        search_combo.current(0)
        search_combo.grid(row=0, column=1, padx=5, pady=10)

        ttk.Entry(Search_frame, width=20).grid(row=0, column=2, padx=5)

        Button(Search_frame, text="Search", width=10,
               bg="blue", fg="white").grid(row=0, column=3, padx=5)

        Button(Search_frame, text="Show All", width=10,
               bg="blue", fg="white").grid(row=0, column=4, padx=5)

               # TABLE FRAME
        table_frame = Frame(RIGHT_frame, bd=2, relief=RIDGE, bg="white")
        table_frame.place(x=5, y=80, width=635, height=400)

        # Configure grid
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        # Scrollbars
        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        # Treeview
        self.student_table = ttk.Treeview(
            table_frame,
            columns=("dep", "course", "year", "sem", "id", "name", "div",
                     "roll", "gender", "dob", "email", "phone",
                     "address", "teacher", "photo"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        # Attach scrollbars
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        # Grid placement
        self.student_table.grid(row=0, column=0, sticky="nsew")
        scroll_y.grid(row=0, column=1, sticky="ns")
        scroll_x.grid(row=1, column=0, sticky="ew")

        # Headings + column width
        for col in ("dep", "course", "year", "sem", "id", "name", "div",
                    "roll", "gender", "dob", "email", "phone",
                    "address", "teacher", "photo"):
            self.student_table.heading(col, text=col.upper())
            self.student_table.column(col, width=120, stretch=NO)
            self.student_table.bind("<ButtonRelease>",self.get_cursor)

        self.student_table["show"] = "headings"
        self.fetch_data()

    def add_data(self):
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(
                    host="127.0.0.1",
                    user="root",
                    password="Manish@2003",
                    database="facerecognition",
                    use_pure=True
                )
                my_cursor = conn.cursor()

                my_cursor.execute(
                    "INSERT INTO student VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                    (
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_std_id.get(),
                        self.var_std_name.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_teacher.get(),
                        self.var_radio1.get()
                    )
                )

                conn.commit()
                self.fetch_data()
                conn.close()

                messagebox.showinfo("Success", "Student Added Successfully", parent=self.root)

            except Exception as es:
                messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)

    # ================= FETCH DATA =================
    def fetch_data(self):
        conn = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="Manish@2003",
            database="facerecognition",
            use_pure=True
        )

        my_cursor = conn.cursor()
        my_cursor.execute("SELECT * FROM student")
        data = my_cursor.fetchall()

        if len(data) != 0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("", END, values=i)

        conn.close()
 #Get cursor
    def get_cursor(self,event=""):
          cursor_focus=self.student_table.focus()
          content=self.student_table.item(cursor_focus)
          data=content["values"]
          
          self.var_dep.set(data[0]),
          self.var_course.set(data[1]),
          self.var_year.set(data[2]),
          self.var_semester.set(data[3]),
          self.var_std_id.set(data[4]),
          self.var_std_name.set(data[5]),
          self.var_div.set(data[6]),
          self.var_roll.set(data[7]),
          self.var_gender.set(data[8]),
          self.var_dob.set(data[9]),
          self.var_email.set(data[10]),
          self.var_phone.set(data[11]),
          self.var_address.set(data[12]),
          self.var_teacher.set(data[13]),
          self.var_radio1.set(data[14])
          
          
   # ================= UPDATE DATA =================
    # ================= UPDATE DATA =================
    def update_data(self):
     if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
        messagebox.showerror("Error", "All Fields are required", parent=self.root)
     else:
        try:
            update = messagebox.askyesno("Update", "Do you want to update this student details", parent=self.root)

            if update:
                conn = mysql.connector.connect(
                    host="127.0.0.1",
                    user="root",
                    password="Manish@2003",
                    database="facerecognition",
                    use_pure=True
                )

                my_cursor = conn.cursor()

                my_cursor.execute("""
                    UPDATE student SET
                        Dep=%s,
                        Course=%s,
                        Year=%s,
                        Semester=%s,
                        Name=%s,
                        Divison=%s,
                        Roll=%s,
                        Gender=%s,
                        Dob=%s,
                        Email=%s,
                        Phone=%s,
                        Address=%s,
                        Teacher=%s,
                        PhotoSample=%s
                    WHERE Student_id=%s
                """, (
                    self.var_dep.get(),
                    self.var_course.get(),
                    self.var_year.get(),
                    self.var_semester.get(),
                    self.var_std_name.get(),
                    self.var_div.get(),
                    self.var_roll.get(),
                    self.var_gender.get(),
                    self.var_dob.get(),
                    self.var_email.get(),
                    self.var_phone.get(),
                    self.var_address.get(),
                    self.var_teacher.get(),
                    self.var_radio1.get(),
                    self.var_std_id.get()
                ))

                conn.commit()
                conn.close()

                self.fetch_data()
                messagebox.showinfo("Success", "Updated Successfully", parent=self.root)

        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)
      
      
      #delete function
    def delete_data(self):
     if self.var_std_id.get() == "":
        messagebox.showerror("Error", "Student ID is required", parent=self.root)
     else:
        try:
            delete = messagebox.askyesno(
                "Student Delete Page",
                "Do you want to delete this record?",
                parent=self.root
            )

            if delete:
                conn = mysql.connector.connect(
                    host="127.0.0.1",
                    user="root",
                    password="Manish@2003",
                    database="facerecognition",
                    use_pure=True
                )

                my_cursor = conn.cursor()

                sql = "DELETE FROM student WHERE Student_id=%s"
                val = (self.var_std_id.get(),)

                my_cursor.execute(sql, val)

                conn.commit()
                conn.close()

                self.fetch_data()

                messagebox.showinfo(
                    "Success",
                    "Student deleted successfully",
                    parent=self.root
                )

        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)      
                          
        #Reset button
        
    def reset_data(self):
          self.var_dep.set("Select Department")
          self.var_course.set("Select Course")
          self.var_year.set("Select Year")
          self.var_semester.set("Select Semester")
          self.var_std_id.set("")
          self.var_std_name.set("")
          self.var_div.set("Select Divison")
          self.var_roll.set("")
          self.var_gender.set("Select")
          self.var_dob.set("")
          self.var_email.set("")
          self.var_phone.set("")
          self.var_teacher.set("")
          self.var_address.set("")
          self.var_radio1.set("")



#==========================Generate data set========================
    def generate_dataset(self):
        # 1. Validation Check
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
            return

        try:
            # 2. Database Connection
            conn = mysql.connector.connect(
                host="127.0.0.1",
                user="root",
                password="Manish@2003",
                database="facerecognition",
                use_pure=True
            )
            my_cursor = conn.cursor()
            
            # Sync data with DB (using Student_id as the primary key)
            my_cursor.execute("""
                UPDATE student SET 
                Dep=%s, Course=%s, Year=%s, Semester=%s, Name=%s, 
                Divison=%s, Roll=%s, Gender=%s, Dob=%s, Email=%s, 
                Phone=%s, Address=%s, Teacher=%s, PhotoSample=%s 
                WHERE Student_id=%s
            """, (
                self.var_dep.get(), self.var_course.get(), self.var_year.get(),
                self.var_semester.get(), self.var_std_name.get(), self.var_div.get(),
                self.var_roll.get(), self.var_gender.get(), self.var_dob.get(),
                self.var_email.get(), self.var_phone.get(), self.var_address.get(),
                self.var_teacher.get(), self.var_radio1.get(), self.var_std_id.get()
            ))
            
            conn.commit()
            self.fetch_data()
            conn.close()

            # 3. OpenCV Setup
            face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

            def face_cropped(img):
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                faces = face_classifier.detectMultiScale(gray, 1.3, 5)
                
                if len(faces) == 0:
                    return None
                
                for (x, y, w, h) in faces:
                    # REDUCE ZOOM: Add a margin (offset) around the face
                    offset = 40 
                    y1 = max(0, y - offset)
                    y2 = min(img.shape[0], y + h + offset)
                    x1 = max(0, x - offset)
                    x2 = min(img.shape[1], x + w + offset)
                    return img[y1:y2, x1:x2]

            # 4. Capture Logic
            cap = cv2.VideoCapture(0)
            
            # REDUCE ZOOM: Set a wider resolution
            cap.set(3, 1280) 
            cap.set(4, 720)
            
            img_id = 0
            while True:
                ret, my_frame = cap.read()
                cropped_face = face_cropped(my_frame)
                
                if cropped_face is not None:
                    img_id += 1
                    # Resize for training consistency
                    face = cv2.resize(cropped_face, (450, 450))
                    face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                    
                    # Save image: user.[id].[count].jpg
                    file_name_path = f"data/user.{self.var_std_id.get()}.{img_id}.jpg"
                    cv2.imwrite(file_name_path, face)
                    
                    # UI feedback on the frame
                    cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)
                    cv2.imshow("Capturing Face Samples", face)

                # Press Enter (13) or reach 100 images to stop
                if cv2.waitKey(1) == 13 or int(img_id) == 100:
                    break

            cap.release()
            cv2.destroyAllWindows()
            messagebox.showinfo("Result", "Generating data sets completed successfully!")

        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)
            
    def update_photo_window(self):
      new_win = Toplevel(self.root)
      self.app = Update_Photo(new_win)         
                      
                      
          
           
          
            
                              
            
                
                
            
    
          
 
                
                
     
      
                      


if __name__ == "__main__":
    root = Tk()
    obj = Student(root)
    root.mainloop()