from tkinter import *
from tkinter import ttk, messagebox
import pymysql
from datetime import date
import os

# ================= Database =================

def connect():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="Sharma_16@03",
        database="expense_tracker"
    )

# ================= Save Expense =================

def save_expense():

    name = expense_name.get()
    category = category_box.get()
    amount = amount_entry.get()
    expense_date = date_entry.get()
    payment = payment_box.get()
    description = description_text.get("1.0", END).strip()

    if name == "" or category == "" or amount == "" or payment == "":
        messagebox.showwarning("Warning","Please fill all required fields.")
        return

    try:

        conn = connect()
        cursor = conn.cursor()

        sql = """
        INSERT INTO expense_details
        (expense_name,category,amount,expense_date,payment_method,description)

        VALUES(%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(sql,
        (
            name,
            category,
            amount,
            expense_date,
            payment,
            description
        ))

        conn.commit()

        conn.close()

        messagebox.showinfo("Success","Expense Added Successfully!")

        clear()

    except Exception as e:

        messagebox.showerror("Database Error",str(e))

# ================= Clear =================

def clear():

    expense_name.delete(0,END)
    category_box.set("")
    amount_entry.delete(0,END)
    date_entry.delete(0,END)
    date_entry.insert(0,str(date.today()))
    payment_box.set("")
    description_text.delete("1.0",END)

# ================= Back =================

def back():

    root.destroy()
    os.system("python Dashboard.py")

# ================= Window =================

root = Tk()

root.title("Add Expense")

root.geometry("1366x768")

root.configure(bg="#0B1F33")

# ================= Heading =================

Label(
    root,
    text="ADD EXPENSE",
    font=("Arial",28,"bold"),
    bg="#0B1F33",
    fg="white"
).pack(pady=20)

frame = Frame(root,bg="white",bd=4,relief=RIDGE)

frame.place(x=320,y=100,width=720,height=560)

# Expense Name

Label(frame,text="Expense Name",font=("Arial",14),bg="white").place(x=50,y=40)

expense_name = Entry(frame,font=("Arial",14),width=30)

expense_name.place(x=260,y=40)

# Category

Label(frame,text="Category",font=("Arial",14),bg="white").place(x=50,y=100)

category_box = ttk.Combobox(frame,font=("Arial",13),width=28)

category_box["values"]=(
    "Food",
    "Travel",
    "Shopping",
    "Medical",
    "Education",
    "Bills",
    "Entertainment",
    "Fuel",
    "Other"
)

category_box.place(x=260,y=100)

# Amount

Label(frame,text="Amount(₹)",font=("Arial",14),bg="white").place(x=50,y=160)

amount_entry = Entry(frame,font=("Arial",14),width=30)

amount_entry.place(x=260,y=160)

# Date

Label(frame,text="Date",font=("Arial",14),bg="white").place(x=50,y=220)

date_entry = Entry(frame,font=("Arial",14),width=30)

date_entry.place(x=260,y=220)

date_entry.insert(0,str(date.today()))

# Payment

Label(frame,text="Payment Method",font=("Arial",14),bg="white").place(x=50,y=280)

payment_box = ttk.Combobox(frame,font=("Arial",13),width=28)

payment_box["values"]=(
    "Cash",
    "UPI",
    "Debit Card",
    "Credit Card",
    "Net Banking"
)

payment_box.place(x=260,y=280)

# Description

Label(frame,text="Description",font=("Arial",14),bg="white").place(x=50,y=340)

description_text = Text(frame,width=35,height=5,font=("Arial",12))

description_text.place(x=260,y=340)

# Buttons

Button(
    frame,
    text="Save",
    font=("Arial",12,"bold"),
    bg="green",
    fg="white",
    width=12,
    command=save_expense
).place(x=120,y=470)

Button(
    frame,
    text="Clear",
    font=("Arial",12,"bold"),
    bg="#1E90FF",
    fg="white",
    width=12,
    command=clear
).place(x=300,y=470)

Button(
    frame,
    text="Back",
    font=("Arial",12,"bold"),
    bg="red",
    fg="white",
    width=12,
    command=back
).place(x=480,y=470)

root.mainloop()