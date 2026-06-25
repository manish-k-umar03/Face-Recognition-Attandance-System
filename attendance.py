from tkinter import *
from tkinter import ttk, messagebox
import mysql.connector
import csv
from PIL import Image, ImageTk
from tkcalendar import DateEntry
from datetime import datetime

class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Attendance Management System")

        # Variables
        self.var_atten_id = StringVar()
        self.var_atten_roll = StringVar()
        self.var_atten_name = StringVar()
        self.var_atten_dep = StringVar()
        self.var_atten_time = StringVar() # Time variable
        self.var_atten_date = StringVar()
        self.var_atten_status = StringVar()

        # Title
        title_lbl = Label(self.root, text="ATTENDANCE MANAGEMENT SYSTEM", font=("times new roman", 30, "bold"), bg="white", fg="darkgreen")
        title_lbl.place(x=0, y=0, width=1530, height=45)

        main_frame = Frame(self.root, bd=2, bg="#f5f5f5")
        main_frame.place(x=10, y=55, width=1500, height=720)

        # ========================= LEFT SIDE FRAME =========================
        Left_Frame = LabelFrame(main_frame, bd=2, relief="ridge", text="Student Attendance Details", font=("times new roman", 12, "bold"), bg="white")
        Left_Frame.place(x=10, y=10, width=730, height=680)

        # 1. Top Image
        try:
            img_left = Image.open(r"C:\Users\DHURV\Downloads\Face Recognition System\college_images\face-recognition.png")
            img_left = img_left.resize((710, 130), Image.Resampling.LANCZOS)
            self.photoimg_left = ImageTk.PhotoImage(img_left)
            img_lbl = Label(Left_Frame, image=self.photoimg_left, bd=1, relief="ridge")
            img_lbl.place(x=5, y=5, width=710, height=130)
        except Exception:
            Label(Left_Frame, text="Image Not Found", bg="gray").place(x=5, y=5, width=710, height=130)

        # 2. Labels and Entry Fields
        entry_frame = Frame(Left_Frame, bg="white")
        entry_frame.place(x=5, y=145, width=710, height=300)

        lbl_font = ("times new roman", 11, "bold")
        
        # Row 0: ID and Roll
        Label(entry_frame, text="Attendance ID:", font=lbl_font, bg="white").grid(row=0, column=0, padx=10, pady=12, sticky=W)
        Entry(entry_frame, textvariable=self.var_atten_id, width=20, font=("arial", 11), bd=1, relief="solid").grid(row=0, column=1, padx=10, pady=12)

        Label(entry_frame, text="Roll No:", font=lbl_font, bg="white").grid(row=0, column=2, padx=10, pady=12, sticky=W)
        Entry(entry_frame, textvariable=self.var_atten_roll, width=20, font=("arial", 11), bd=1, relief="solid").grid(row=0, column=3, padx=10, pady=12)

        # Row 1: Name and Department
        Label(entry_frame, text="Name:", font=lbl_font, bg="white").grid(row=1, column=0, padx=10, pady=12, sticky=W)
        Entry(entry_frame, textvariable=self.var_atten_name, width=20, font=("arial", 11), bd=1, relief="solid").grid(row=1, column=1, padx=10, pady=12)

        Label(entry_frame, text="Department:", font=lbl_font, bg="white").grid(row=1, column=2, padx=10, pady=12, sticky=W)
        Entry(entry_frame, textvariable=self.var_atten_dep, width=20, font=("arial", 11), bd=1, relief="solid").grid(row=1, column=3, padx=10, pady=12)

        # Row 2: Time and Date
        Label(entry_frame, text="Time:", font=lbl_font, bg="white").grid(row=2, column=0, padx=10, pady=12, sticky=W)
        Entry(entry_frame, textvariable=self.var_atten_time, width=20, font=("arial", 11), bd=1, relief="solid").grid(row=2, column=1, padx=10, pady=12)

        Label(entry_frame, text="Select Date:", font=lbl_font, bg="white").grid(row=2, column=2, padx=10, pady=12, sticky=W)
        self.cal = DateEntry(entry_frame, width=19, background='darkblue', foreground='white', borderwidth=2, date_pattern='dd/mm/yyyy')
        self.cal.grid(row=2, column=3, padx=10, pady=12)

        # Row 3: Status
        Label(entry_frame, text="Status:", font=lbl_font, bg="white").grid(row=3, column=0, padx=10, pady=12, sticky=W)
        self.atten_status = ttk.Combobox(entry_frame, textvariable=self.var_atten_status, font=("arial", 10), state="readonly", width=18)
        self.atten_status["values"] = ("Present", "Absent")
        self.atten_status.grid(row=3, column=1, padx=10, pady=12)

        # 3. Buttons
        # --- 3. Buttons (Adjusted y and height) ---
        btn_frame = Frame(Left_Frame, bd=2, bg="white")
        btn_frame.place(x=5, y=440, width=715, height=100) # Reduced height slightly

        Button(btn_frame, text="Filter by Date", command=self.fetch_by_date, width=16, font=("arial", 11, "bold"), bg="#ff9800", fg="white").grid(row=0, column=0, padx=8, pady=8)
        Button(btn_frame, text="Show All Data", command=self.fetch_data, width=16, font=("arial", 11, "bold"), bg="#4caf50", fg="white").grid(row=0, column=1, padx=8, pady=8)
        Button(btn_frame, text="Export CSV", command=self.export_csv, width=16, font=("arial", 11, "bold"), bg="#2196f3", fg="white").grid(row=1, column=0, padx=8, pady=8)
        Button(btn_frame, text="Clear Fields", command=self.reset_data, width=16, font=("arial", 11, "bold"), bg="#f44336", fg="white").grid(row=1, column=1, padx=8, pady=8)

        # --- 4. Search Section (Moved Up to y=545) ---
        search_frame = LabelFrame(Left_Frame, bd=2, relief="ridge", text="Search & Print Report", 
                                 font=("times new roman", 11, "bold"), bg="white", fg="#673ab7")
        search_frame.place(x=5, y=545, width=715, height=85) # Moved significantly higher

        lbl_font = ("times new roman", 11, "bold")
        
        Label(search_frame, text="Roll No:", font=lbl_font, bg="white").grid(row=0, column=0, padx=10, pady=10, sticky=W)
        self.var_search_roll = StringVar()
        # Entry box for Roll Number
        Entry(search_frame, textvariable=self.var_search_roll, width=15, font=("arial", 11), bd=1, relief="solid").grid(row=0, column=1, padx=5, pady=10)

        # Helper text
        Label(search_frame, text="(Uses Calendar Date)", font=("arial", 9, "italic"), bg="white", fg="gray").grid(row=0, column=2, padx=5)

        # Search Button
        Button(search_frame, text="Search & Print", command=self.search_attendance, 
               width=16, font=("arial", 11, "bold"), bg="#673ab7", fg="white", cursor="hand2").grid(row=0, column=3, padx=10, pady=10)

        # The 'Selected Date' is pulled from self.cal automatically
        desc_lbl = Label(search_frame, text="(Uses Selected Date)", font=("arial", 9, "italic"), bg="white", fg="gray")
        desc_lbl.grid(row=0, column=2, padx=(0, 20), pady=15)

        Button(search_frame, text="Search & Print", command=self.search_attendance, 
               width=18, font=("arial", 11, "bold"), bg="#673ab7", fg="white", cursor="hand2").grid(row=0, column=3, padx=10, pady=15)
        # --- Update Button Frame ---
        btn_frame = Frame(Left_Frame, bd=2, bg="white")
        btn_frame.place(x=5, y=440, width=715, height=100)

        Button(btn_frame, text="Filter by Date", command=self.fetch_by_date, width=16, font=("arial", 11, "bold"), bg="#ff9800", fg="white").grid(row=0, column=0, padx=8, pady=8)
        Button(btn_frame, text="Show All Data", command=self.fetch_data, width=16, font=("arial", 11, "bold"), bg="#4caf50", fg="white").grid(row=0, column=1, padx=8, pady=8)
        
        # New Delete Button (Red)
        Button(btn_frame, text="Delete Record", command=self.delete_data, width=16, font=("arial", 11, "bold"), bg="#910000", fg="white").grid(row=0, column=2, padx=8, pady=8)
        
        Button(btn_frame, text="Export CSV", command=self.export_csv, width=16, font=("arial", 11, "bold"), bg="#2196f3", fg="white").grid(row=1, column=0, padx=8, pady=8)
        Button(btn_frame, text="Clear Fields", command=self.reset_data, width=16, font=("arial", 11, "bold"), bg="#607d8b", fg="white").grid(row=1, column=1, padx=8, pady=8)

        # ========================= RIGHT SIDE FRAME =========================
        Right_Frame = LabelFrame(main_frame, bd=2, relief="ridge", text="Attendance Records", font=("times new roman", 12, "bold"), bg="white")
        Right_Frame.place(x=750, y=10, width=730, height=680)

        table_frame = Frame(Right_Frame, bd=2, relief="ridge", bg="white")
        table_frame.place(x=5, y=5, width=710, height=580) 

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.AttendanceTable = ttk.Treeview(table_frame, 
                                            column=("id", "roll", "name", "dep", "time", "date", "status"), 
                                            xscrollcommand=scroll_x.set, 
                                            yscrollcommand=scroll_y.set)

        scroll_x.config(command=self.AttendanceTable.xview)
        scroll_y.config(command=self.AttendanceTable.yview)

        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        self.AttendanceTable.grid(row=0, column=0, sticky="nsew")
        scroll_y.grid(row=0, column=1, sticky="ns")
        scroll_x.grid(row=1, column=0, sticky="ew")

        self.AttendanceTable.heading("id", text="ID")
        self.AttendanceTable.heading("roll", text="Roll")
        self.AttendanceTable.heading("name", text="Name")
        self.AttendanceTable.heading("dep", text="Dept")
        self.AttendanceTable.heading("time", text="Time")
        self.AttendanceTable.heading("date", text="Date")
        self.AttendanceTable.heading("status", text="Status")
        self.AttendanceTable["show"] = "headings"

        for col in ("id", "roll", "name", "dep", "time", "date", "status"):
            self.AttendanceTable.column(col, width=95)

        self.AttendanceTable.bind("<ButtonRelease-1>", self.get_cursor)
        self.fetch_data()

    # --- Methods ---
    # Ensure this is inside the Attendance class
    def delete_data(self):
        # Get the ID from the entry variable
        target_id = self.var_atten_id.get()
        
        if target_id == "":
            messagebox.showerror("Error", "First, click a record in the table to select it.", parent=self.root)
            return

        confirm = messagebox.askyesno("Confirm Delete", f"Delete record ID: {target_id}?", parent=self.root)
        if confirm:
            try:
                conn = mysql.connector.connect(
                    host="127.0.0.1", 
                    user="root", 
                    password="Manish@2003", 
                    database="facerecognition", 
                    use_pure=True
                )
                my_cursor = conn.cursor()
                
                # Use your specific column name
                query = "DELETE FROM attendance WHERE Attendance_id=%s"
                my_cursor.execute(query, (target_id,))
                
                # CRITICAL: Commit saves the change to the hard drive
                conn.commit()
                conn.close()

                # RESET the GUI
                self.reset_data() # Clear the entry boxes
                self.fetch_data() # Clear and reload the table
                
                messagebox.showinfo("Success", "Record deleted and table refreshed!", parent=self.root)

            except Exception as es:
                messagebox.showerror("Database Error", f"Error: {str(es)}", parent=self.root)
    def search_attendance(self):
        roll = self.var_search_roll.get()
        date = self.cal.get_date().strftime("%d/%m/%Y")

        if roll == "":
            messagebox.showerror("Error", "Please enter a Roll Number", parent=self.root)
            return

        try:
            conn = mysql.connector.connect(host="127.0.0.1", user="root", password="Manish@2003", database="facerecognition", use_pure=True)
            my_cursor = conn.cursor()
            query = "SELECT * FROM attendance WHERE Roll=%s AND Date=%s"
            my_cursor.execute(query, (roll, date))
            row = my_cursor.fetchone()

            if row:
                self.open_print_window(row)
            else:
                messagebox.showerror("Not Found", f"No attendance record found for Roll: {roll} on {date}", parent=self.root)
            
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Database Error: {str(es)}", parent=self.root)

    def open_print_window(self, data):
        # Create a new window
        print_win = Toplevel(self.root)
        print_win.title("Attendance Report")
        print_win.geometry("400x500")
        print_win.config(bg="white")

        # Report Content
        report_frame = Frame(print_win, bg="white", bd=2, relief="solid")
        report_frame.place(x=20, y=20, width=360, height=400)

        Label(report_frame, text="ATTENDANCE REPORT", font=("times new roman", 16, "bold"), bg="white").pack(pady=10)
        Label(report_frame, text="----------------------------------", bg="white").pack()

        details = [
            f"Attendance ID: {data[0]}",
            f"Roll Number:   {data[1]}",
            f"Student Name:  {data[2]}",
            f"Department:    {data[3]}",
            f"Date:          {data[5]}",
            f"Time:          {data[4]}",
            f"Status:        {data[6]}"
        ]

        for detail in details:
            Label(report_frame, text=detail, font=("lucida console", 11), bg="white", anchor="w", justify=LEFT).pack(pady=5, padx=20, fill=X)

        Label(report_frame, text="----------------------------------", bg="white").pack(pady=10)
        Label(report_frame, text="Generated by M.D. Software Solution", font=("arial", 8, "italic"), bg="white").pack()

        # Print Button (Simplified - triggers system print dialog if configured)
        def print_report():
            messagebox.showinfo("Print", "Sending to Printer...", parent=print_win)
            # In a real environment, you'd use 'os.startfile(file, "print")' after saving as text/pdf
        
        Button(print_win, text="Print Report", command=print_report, bg="darkgreen", fg="white", font=("arial", 11, "bold")).place(x=140, y=440)
    def fetch_data(self):
        # 1. ALWAYS clear the table first
        self.AttendanceTable.delete(*self.AttendanceTable.get_children())
        
        try:
            conn = mysql.connector.connect(
                host="127.0.0.1", 
                user="root", 
                password="Manish@2003", 
                database="facerecognition", 
                use_pure=True
            )
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT * FROM attendance")
            data = my_cursor.fetchall()

            if len(data) != 0:
                for i in data:
                    self.AttendanceTable.insert("", END, values=i)
            
            conn.close()
            # 2. Force the GUI to update visually
            self.root.update_idletasks()
            
        except Exception as es:
            messagebox.showerror("Error", f"Fetch Error: {str(es)}", parent=self.root)

    # Ensure this is inside the Attendance class
    def fetch_by_date(self):
        selected_date = self.cal.get_date().strftime("%d/%m/%Y")
        try:
            conn = mysql.connector.connect(host="127.0.0.1", user="root", password="Manish@2003", database="facerecognition", use_pure=True)
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT * FROM attendance WHERE Date=%s", (selected_date,))
            data = my_cursor.fetchall()

            if len(data) != 0:
                self.AttendanceTable.delete(*self.AttendanceTable.get_children())
                for i in data:
                    self.AttendanceTable.insert("", END, values=i)
            else:
                self.AttendanceTable.delete(*self.AttendanceTable.get_children())
                messagebox.showerror("Error", f"No records found for {selected_date}", parent=self.root)
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Database Error: {str(es)}", parent=self.root)

    def get_cursor(self, event=""):
        cursor_row = self.AttendanceTable.focus()
        content = self.AttendanceTable.item(cursor_row)
        rows = content['values']
        if rows:
            self.var_atten_id.set(rows[0])
            self.var_atten_roll.set(rows[1])
            self.var_atten_name.set(rows[2])
            self.var_atten_dep.set(rows[3])
            self.var_atten_time.set(rows[4]) # Correctly mapping Time from table to variable
            self.var_atten_date.set(rows[5])
            self.var_atten_status.set(rows[6])

    def export_csv(self):
        try:
            with open("attendance.csv", "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["ID", "Roll", "Name", "Department", "Time", "Date", "Status"])
                for i in self.AttendanceTable.get_children():
                    writer.writerow(self.AttendanceTable.item(i)['values'])
            messagebox.showinfo("Export", "Attendance exported successfully!")
        except Exception as es:
            messagebox.showerror("Error", str(es))

    def reset_data(self):
        self.var_atten_id.set("")
        self.var_atten_roll.set("")
        self.var_atten_name.set("")
        self.var_atten_dep.set("")
        self.var_atten_time.set("")
        self.var_atten_status.set("")
        

if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()