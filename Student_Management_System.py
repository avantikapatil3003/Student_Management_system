import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

'''-------------------------DATABASE CONNECTION--------------------------------------------------'''

def connect_database():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="admin",
        database="student_db")


'''---------------------------------Main window-----------------------------------------------'''

root = tk.Tk()
root.title("Student Management system")
root.geometry("900x500")
root.config(bg="#dbeaf2")


'''#---------------------------------Variables----------------------------------------------------'''

roll_no_var = tk.StringVar()
name_var = tk.StringVar()
email_var = tk.StringVar()
gender_var = tk.StringVar()
contact_var = tk.StringVar()
dob_var = tk.StringVar()


'''-------------------------------FUNCTIONS----------------------------------------------'''

def add_student():
    if roll_no_var.get() == "" or name_var.get() == "":
        messagebox.showerror("Error", "All fields are required !")
        return

    con=connect_database()
    cur=con.cursor()
    cur.execute("INSERT INTO student VALUES (%s,%s.%s,%s,$s,$s,$s)", (
        roll_no_var.get(),
        name_var.get(),
        email_var.get(),
        gender_var.get(),
        contact_var.get(),
        dob_var.get(),
        txt_address.get("1.0", tk.END)
    ))
    con.commit()
    fetch_data()
    clear()
    con.close()
    messagebox.showinfo("Success", "Student added successfully!")


def fetch_data():
    con = connect_database()
    cur = con.cursor()
    cur.execute("select * from student")
    rows = cur.fetchall()
    if len(rows) !=0:
        student_table.delete(*student_table.get_children())
        for row in rows:
            student_table.insert('', tk.END, values=row)
        con.close()

def clear():
    roll_no_var.set("")
    name_var.set("")
    email_var.set("")
    gender_var.set("")
    contact_var.set("")
    dob_var.set("")
    txt_address.delete("1.0", tk.END)


def get_cursor(event):
    cursor_row = student_table.focus()
    content = student_table.item(cursor_row)
    row = content['values']
    roll_no_var.set(row[0])
    name_var.set(row[1])
    email_var.set(row[2])
    gender_var.set(row[3])
    contact_var.set(row[4])
    dob_var.set(row[5])
    txt_address.delete("1.0", tk.END)
    txt_address.insert(tk.END, row[6])


def update_data():
    con = connect_database()
    cur = con.cursor()
    cur.execute("""
    UPDATE students SET name=%s, email=%s, gender=%s, contact=%s, dob=%s, address=%s, WHERE roll_no=%s
    """, (
        name_var.get(),
        email_var.get(),
        gender_var.get(),
        contact_var.get(),
        dob_var.get(),
        txt_address.get("1.0", tk.END),
        roll_no_var.get()
    ))
    con.commit()
    fetch_data()
    clear()
    con.close()
    messagebox.showinfo("updated", "Record updated successfully!")


def delete_data():
    con = connect_database()
    cur = con.cursor()
    cur.execute("DELETE FROM students WHERE roll_no=%s", (roll_no_var.get(),))
    con.commit()
    con.close()
    fetch_data()
    clear()
    messagebox.showinfo("Deleted", "Record deleted successfully!")


'''#----------------------------------------------GUI LAYOUTS----------------------'''

title = tk.Label(root, text="Student Management System", font=("Arial", 20, "bold"), bg="#004d80", fg="white")
title.pack(side=tk.TOP, fill=tk.X)

# Frame for managing students

Manage_Frame = tk.Frame(root, bd=4, relief=tk.RIDGE, bg="#b3e0ff")
Manage_Frame.place(x=20, y=70, width=380, height=400)

m_title = tk.Label(Manage_Frame, text="Manage Student", bg="#b3e0ff", font=("Arial", 15, "bold"))
m_title.grid(row=0, columnspan=2, pady=10)

lbl_roll = tk.Label(Manage_Frame, text="Roll No", bg="#b3e0ff", font=("Arial", 12))
lbl_roll.grid(row=1, column=0, pady=5, padx=10, sticky="w")
txt_roll = tk.Entry(Manage_Frame, textvariable=roll_no_var, font=("Arial", 12))
txt_roll.grid(row=1, column=1, pady=5, padx=10, sticky="w")

lbl_name = tk.Label(Manage_Frame, text="Name", bg="#b3e0ff", font=("Arial", 12))
lbl_name.grid(row=2, column=0, pady=5, padx=10, sticky="w")
txt_name = tk.Entry(Manage_Frame, textvariable=name_var, font=("Arial", 12))
txt_name.grid(row=2, column=1, pady=5, padx=10, sticky="w")

lbl_email = tk.Label(Manage_Frame, text="Email", bg="#b3e0ff", font=("Arial", 12))
lbl_email.grid(row=3, column=0, pady=5, padx=10, sticky="w")
txt_email = tk.Entry(Manage_Frame, textvariable=email_var, font=("Arial", 12))
txt_email.grid(row=3, column=1, pady=5, padx=10, sticky="w")

lbl_gender = tk.Label(Manage_Frame, text="Gender", bg="#b3e0ff", font=("Arial", 12))
lbl_gender.grid(row=4, column=0, pady=5, padx=10, sticky="w")
combo_gender = ttk.Combobox(Manage_Frame, textvariable=gender_var, font=("Arial", 12))
combo_gender['values'] = ("Male", "Female", "Other")
combo_gender.grid(row=4, column=1, pady=5, padx=10, sticky="w")

lbl_contact = tk.Label(Manage_Frame, text="Contact", bg="#b3e0ff", font=("Arial", 12))
lbl_contact.grid(row=5, column=0, pady=5, padx=10, sticky="w")
txt_contact = tk.Entry(Manage_Frame, textvariable=contact_var, font=("Arial", 12))
txt_contact.grid(row=5, column=1, pady=5, padx=10, sticky="w")

lbl_dob = tk.Label(Manage_Frame, text="D.O.B", bg="#b3e0ff", font=("Arial", 12))
lbl_dob.grid(row=6, column=0, pady=5, padx=10, sticky="w")
txt_dob = tk.Entry(Manage_Frame, textvariable=dob_var, font=("Arial", 12))
txt_dob.grid(row=6, column=1, pady=5, padx=10, sticky="w")

lbl_address = tk.Label(Manage_Frame, text="Address", bg="#b3e0ff", font=("Arial", 12))
lbl_address.grid(row=7, column=0, pady=5, padx=10, sticky="w")
txt_address = tk.Text(Manage_Frame, width=20, height=3, font=("Arial", 12))
txt_address.grid(row=7, column=1, pady=5, padx=10, sticky="w")


'''Buttons Frame'''

btn_Frame = tk.Frame(Manage_Frame,bd=3, relief=tk.RIDGE, bg="#b3e0ff")
btn_Frame.place(x=10, y=330, width=350)

add_btn = tk.Button(btn_Frame,text="Add", width=8, command=add_student).grid(row=0, column=0, padx=5, pady=5)
update_btn = tk.Button(btn_Frame, text="Update", width=8, command=update_data).grid(row=0,column=1,padx=5,pady=5)
delete_btn = tk.Button(btn_Frame, text="Delete", width=8, command=delete_data).grid(row=0, column=2, padx=5, pady=5)
clear_btn = tk.Button(btn_Frame, text="Clear", width=8, command=clear).grid(row=0, column=3, padx=5, pady=5)
#show_btn = tk.Button(root,text="")
# Frame for displaying data

Detail_Frame = tk.Frame(root, bd=4, relief=tk.RIDGE, bg="#b3e0ff")
Detail_Frame.place(x=420, y=70, width=450, height=400)


'''Table for students'''

scroll_x = tk.Scrollbar(Detail_Frame, orient=tk.HORIZONTAL)
scroll_y = tk.Scrollbar(Detail_Frame, orient=tk.VERTICAL)
student_table = ttk.Treeview(Detail_Frame,
                             columns=("roll", "name", "email", "gender", "contact", "dob", "address"),
                             xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
scroll_x.config(command=student_table.xview)
scroll_y.config(command=student_table.yview)
student_table.heading("roll", text="Roll No")
student_table.heading("name", text="Name")
student_table.heading("email", text="Email")
student_table.heading("gender", text="Gender")
student_table.heading("contact", text="Contact")
student_table.heading("dob", text="D.O.B")
student_table.heading("address", text="Address")
student_table["show"] = "headings"
student_table.pack(fill=tk.BOTH, expand=1)
student_table.bind("<ButtonRelease-1>", get_cursor)

fetch_data()
root.mainloop()















