from tkinter import *
from tkinter import messagebox
import pymysql
import os

# ================= Database Connection =================

def connect():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="Sharma_16@03",      # Change this
        database="expense_tracker"
    )

# ================= Register Function =================

def back_login():
    root.destroy()
    os.system("python LoginPage.py")

def register():

    fullname = fullname_entry.get()
    username = username_entry.get()
    password = password_entry.get()
    confirm = confirm_entry.get()

    if fullname == "" or username == "" or password == "" or confirm == "":
        messagebox.showwarning("Warning", "All fields are required.")
        return

    if password != confirm:
        messagebox.showerror("Error", "Passwords do not match.")
        return

    try:

        conn = connect()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username=%s",
            (username,)
        )

        row = cursor.fetchone()

        if row:
            messagebox.showerror("Error", "Username already exists.")

        else:

            cursor.execute(
                "INSERT INTO users(fullname,username,password) VALUES(%s,%s,%s)",
                (fullname, username, password)
            )

            conn.commit()

            messagebox.showinfo("Success", "Registration Successful!")

            clear()

        conn.close()

    except Exception as e:
        messagebox.showerror("Database Error", str(e))

# ================= Clear Function =================

def clear():
    fullname_entry.delete(0, END)
    username_entry.delete(0, END)
    password_entry.delete(0, END)
    confirm_entry.delete(0, END)

# ================= Show Password =================

def show_password():

    if check_var.get() == 1:
        password_entry.config(show="")
        confirm_entry.config(show="")
    else:
        password_entry.config(show="*")
        confirm_entry.config(show="*")

# ================= Window =================

root = Tk()

root.title("Smart Expense Tracker - Registration")

window_width = 1366
window_height = 768

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)

root.geometry(f"{window_width}x{window_height}+{x}+{y}")

root.configure(bg="#0B1F33")
root.resizable(False, False)

# ================= Title =================

Label(
    root,
    text="SMART EXPENSE TRACKER",
    font=("Arial",30,"bold"),
    bg="#0B1F33",
    fg="white"
).pack(pady=35)

# ================= Frame =================

frame = Frame(root,bg="white",bd=4,relief=RIDGE)

frame.place(x=390,y=120,width=600,height=520)

Label(
    frame,
    text="REGISTER",
    font=("Arial",24,"bold"),
    bg="white",
    fg="#0B1F33"
).pack(pady=20)

# ================= Full Name =================

Label(frame,text="Full Name",font=("Arial",14),bg="white").place(x=60,y=90)

fullname_entry = Entry(frame,font=("Arial",14),width=28)

fullname_entry.place(x=220,y=90)

# ================= Username =================

Label(frame,text="Username",font=("Arial",14),bg="white").place(x=60,y=150)

username_entry = Entry(frame,font=("Arial",14),width=28)

username_entry.place(x=220,y=150)

# ================= Password =================

Label(frame,text="Password",font=("Arial",14),bg="white").place(x=60,y=210)

password_entry = Entry(frame,font=("Arial",14),width=28,show="*")

password_entry.place(x=220,y=210)

# ================= Confirm Password =================

Label(frame,text="Confirm Password",font=("Arial",14),bg="white").place(x=60,y=270)

confirm_entry = Entry(frame,font=("Arial",14),width=28,show="*")

confirm_entry.place(x=220,y=270)

# ================= Show Password =================

check_var = IntVar()

Checkbutton(
    frame,
    text="Show Password",
    variable=check_var,
    command=show_password,
    bg="white",
    font=("Arial",11)
).place(x=220,y=310)

# ================= Buttons =================

Button(
    frame,
    text="Register",
    font=("Arial",12,"bold"),
    bg="#2E8B57",
    fg="white",
    width=14,
    command=register
).place(x=100,y=390)

Button(
    frame,
    text="Clear",
    font=("Arial",12,"bold"),
    bg="#1E90FF",
    fg="white",
    width=14,
    command=clear
).place(x=260,y=390)

Button(
    frame,
    text="Back",
    font=("Arial",12,"bold"),
    bg="#FF8C00",
    fg="white",
    width=14,
    command=back_login
).place(x=420,y=390)

Label(
    root,
    text="Developed using Python | Tkinter | MySQL",
    font=("Arial",11),
    bg="#0B1F33",
    fg="white"
).pack(side=BOTTOM,pady=20)

root.mainloop()