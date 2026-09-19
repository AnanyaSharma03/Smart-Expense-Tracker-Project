from tkinter import *
from tkinter import messagebox
import pymysql
import os

root = Tk()
root.title("Smart Expense Tracker - Login")

# ================= Laptop Window Size =================

window_width = 1366
window_height = 768

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)

root.geometry(f"{window_width}x{window_height}+{x}+{y}")
root.resizable(False, False)
root.configure(bg="#0B1F33")

# ================= Functions =================
def open_register():
    root.destroy()
    os.system("python RegistrationPage.py")

def login():

    username = user_entry.get()
    password = pass_entry.get()

    if username == "" or password == "":
        messagebox.showwarning(
            "Warning",
            "Please enter Username and Password"
        )
        return

    try:

        conn = pymysql.connect(
            host="localhost",
            user="root",
            password="Sharma_16@03",
            database="expense_tracker"
        )

        cursor = conn.cursor()

        sql = "SELECT * FROM users WHERE username=%s AND password=%s"

        cursor.execute(sql, (username, password))

        row = cursor.fetchone()

        if row:

            messagebox.showinfo(
                "Success",
                "Login Successful"
            )

            root.destroy()

            import Dashboard

        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid Username or Password"
            )

        conn.close()

    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )


def clear():
    user_entry.delete(0, END)
    pass_entry.delete(0, END)


def show_password():
    if check_var.get() == 1:
        pass_entry.config(show="")
    else:
        pass_entry.config(show="*")


# ================= Title =================

title = Label(
    root,
    text="SMART EXPENSE TRACKER",
    font=("Arial", 30, "bold"),
    bg="#0B1F33",
    fg="white"
)
title.pack(pady=40)

# ================= Login Frame =================

frame = Frame(
    root,
    bg="white",
    bd=4,
    relief=RIDGE
)

frame.place(
    x=433,
    y=160,
    width=500,
    height=420
)

# ================= Login Heading =================

Label(
    frame,
    text="LOGIN",
    font=("Arial", 22, "bold"),
    bg="white",
    fg="#0B1F33"
).pack(pady=20)

# ================= Username =================

Label(
    frame,
    text="Username",
    font=("Arial", 14),
    bg="white"
).place(x=50, y=90)

user_entry = Entry(
    frame,
    font=("Arial", 14),
    width=25
)
user_entry.place(x=170, y=90)

# ================= Password =================

Label(
    frame,
    text="Password",
    font=("Arial", 14),
    bg="white"
).place(x=50, y=150)

pass_entry = Entry(
    frame,
    font=("Arial", 14),
    width=25,
    show="*"
)
pass_entry.place(x=170, y=150)

# ================= Show Password =================

check_var = IntVar()

Checkbutton(
    frame,
    text="Show Password",
    variable=check_var,
    command=show_password,
    bg="white",
    font=("Arial", 11)
).place(x=170, y=190)

# ================= Buttons =================

Button(
    frame,
    text="Login",
    font=("Arial", 12, "bold"),
    bg="#2E8B57",
    fg="white",
    width=12,
    command=login
).place(x=40, y=290)

Button(
    frame,
    text="Clear",
    font=("Arial", 12, "bold"),
    bg="#1E90FF",
    fg="white",
    width=12,
    command=clear
).place(x=180, y=290)

Button(
    frame,
    text="Exit",
    font=("Arial", 12, "bold"),
    bg="red",
    fg="white",
    width=12,
    command=root.destroy
).place(x=320, y=290)

Button(
    frame,
    text="Register",
    font=("Arial",12,"bold"),
    bg="#FF8C00",
    fg="white",
    width=12,
    command=open_register
).place(x=180, y=340)

# ================= Footer =================

Label(
    root,
    text="Developed using Python | Tkinter | MySQL",
    font=("Arial", 11),
    bg="#0B1F33",
    fg="white").pack(side=BOTTOM, pady=20)

root.mainloop()