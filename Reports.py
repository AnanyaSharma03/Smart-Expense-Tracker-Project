from tkinter import *
from tkinter import ttk, messagebox
import pymysql
import pandas as pd
import os
from datetime import date

# ======================================================
# DATABASE CONNECTION
# ======================================================

def connect():

    return pymysql.connect(
        host="localhost",
        user="root",
        password="Sharma_16@03",
        database="expense_tracker"
    )


# ======================================================
# LOAD REPORT
# ======================================================

def load_report():

    try:

        conn = connect()

        cursor = conn.cursor()

        cursor.execute("""
        SELECT
        expense_name,
        category,
        amount,
        expense_date,
        payment_method
        FROM expense_details
        """)

        rows = cursor.fetchall()

        columns = [
            "expense_name",
            "category",
            "amount",
            "expense_date",
            "payment_method"
        ]

        df = pd.DataFrame(rows, columns=columns)

        # Convert data types
        df["amount"] = df["amount"].astype(float)
        df["expense_date"] = pd.to_datetime(df["expense_date"])

        conn.close()

        if df.empty:

            messagebox.showinfo(
                "Information",
                "No expense records found."
            )

            return

        # ---------------- Today's Expense ----------------

        today = str(date.today())

        today_total = df[df["expense_date"].astype(str)==today]["amount"].sum()

        # ---------------- Monthly Expense ----------------

        month = str(date.today())[:7]

        monthly_total = df[
            df["expense_date"].astype(str).str.startswith(month)
        ]["amount"].sum()

        # ---------------- Statistics ----------------

        total_records = len(df)

        highest = df["amount"].max()

        lowest = df["amount"].min()

        average = round(df["amount"].mean(),2)

        # ---------------- Labels ----------------

        today_label.config(text=f"₹ {today_total:.2f}")

        month_label.config(text=f"₹ {monthly_total:.2f}")

        record_label.config(text=str(total_records))

        highest_label.config(text=f"₹ {highest:.2f}")

        lowest_label.config(text=f"₹ {lowest:.2f}")

        average_label.config(text=f"₹ {average:.2f}")

        # ---------------- Category Summary ----------------

        category_table.delete(*category_table.get_children())

        category_summary = df.groupby("category")["amount"].sum()

        for category, total in category_summary.items():

            category_table.insert(
                "",
                END,
                values=(category, f"₹ {total:.2f}")
            )

        # ---------------- Payment Summary ----------------

        payment_table.delete(*payment_table.get_children())

        payment_summary = df.groupby("payment_method")["amount"].sum()

        for payment,total in payment_summary.items():

            payment_table.insert(
                "",
                END,
                values=(payment, f"₹ {total:.2f}")
            )

    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )


# ======================================================
# REFRESH
# ======================================================

def refresh():

    load_report()


# ======================================================
# BACK
# ======================================================

def back():

    root.destroy()

    os.system("python Dashboard.py")


# ======================================================
# WINDOW
# ======================================================

root = Tk()

root.title("Expense Reports")

root.geometry("1366x768")

root.configure(bg="#0B1F33")

root.resizable(False,False)

# ======================================================
# TITLE
# ======================================================

Label(
    root,
    text="EXPENSE REPORTS",
    font=("Arial",28,"bold"),
    bg="#0B1F33",
    fg="white"
).pack(pady=10)

# ======================================================
# SUMMARY FRAME
# ======================================================

summary_frame = Frame(root, bg="white", bd=3, relief=RIDGE)

summary_frame.place(x=20, y=70, width=1325, height=180)

# ---------------- Today's Expense ----------------

Label(
    summary_frame,
    text="Today's Expense",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=30,y=20)

today_label = Label(
    summary_frame,
    text="₹0.00",
    font=("Arial",18,"bold"),
    fg="green",
    bg="white"
)

today_label.place(x=40,y=60)

# ---------------- Monthly Expense ----------------

Label(
    summary_frame,
    text="Monthly Expense",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=260,y=20)

month_label = Label(
    summary_frame,
    text="₹0.00",
    font=("Arial",18,"bold"),
    fg="#1E90FF",
    bg="white"
)

month_label.place(x=280,y=60)

# ---------------- Total Records ----------------

Label(
    summary_frame,
    text="Total Expenses",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=500,y=20)

record_label = Label(
    summary_frame,
    text="0",
    font=("Arial",18,"bold"),
    fg="#8E44AD",
    bg="white"
)

record_label.place(x=540,y=60)

# ---------------- Highest Expense ----------------

Label(
    summary_frame,
    text="Highest Expense",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=720,y=20)

highest_label = Label(
    summary_frame,
    text="₹0.00",
    font=("Arial",18,"bold"),
    fg="red",
    bg="white"
)

highest_label.place(x=740,y=60)

# ---------------- Lowest Expense ----------------

Label(
    summary_frame,
    text="Lowest Expense",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=970,y=20)

lowest_label = Label(
    summary_frame,
    text="₹0.00",
    font=("Arial",18,"bold"),
    fg="#FF8C00",
    bg="white"
)

lowest_label.place(x=990,y=60)

# ---------------- Average Expense ----------------

Label(
    summary_frame,
    text="Average Expense",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=1160,y=20)

average_label = Label(
    summary_frame,
    text="₹0.00",
    font=("Arial",18,"bold"),
    fg="#16A085",
    bg="white"
)

average_label.place(x=1180,y=60)

# ======================================================
# BUTTONS
# ======================================================

Button(
    summary_frame,
    text="Refresh",
    bg="#1E90FF",
    fg="white",
    font=("Arial",11,"bold"),
    width=12,
    command=refresh
).place(x=430,y=125)

Button(
    summary_frame,
    text="Back",
    bg="red",
    fg="white",
    font=("Arial",11,"bold"),
    width=12,
    command=back
).place(x=610,y=125)

# ======================================================
# CATEGORY SUMMARY FRAME
# ======================================================

category_frame = Frame(root, bg="white", bd=3, relief=RIDGE)

category_frame.place(x=20, y=280, width=620, height=450)

Label(
    category_frame,
    text="CATEGORY SUMMARY",
    font=("Arial",16,"bold"),
    bg="white",
    fg="#0B1F33"
).pack(pady=10)

category_table = ttk.Treeview(
    category_frame,
    columns=("Category","Total"),
    show="headings",
    height=16
)

category_table.heading("Category", text="Category")
category_table.heading("Total", text="Total Amount")

category_table.column("Category", width=250, anchor=CENTER)
category_table.column("Total", width=250, anchor=CENTER)

category_table.pack(fill=BOTH, expand=True)

# ======================================================
# PAYMENT SUMMARY FRAME
# ======================================================

payment_frame = Frame(root, bg="white", bd=3, relief=RIDGE)

payment_frame.place(x=705, y=280, width=640, height=450)

Label(
    payment_frame,
    text="PAYMENT METHOD SUMMARY",
    font=("Arial",16,"bold"),
    bg="white",
    fg="#0B1F33"
).pack(pady=10)

payment_table = ttk.Treeview(
    payment_frame,
    columns=("Method","Total"),
    show="headings",
    height=16
)

payment_table.heading("Method", text="Payment Method")
payment_table.heading("Total", text="Total Amount")

payment_table.column("Method", width=270, anchor=CENTER)
payment_table.column("Total", width=270, anchor=CENTER)

payment_table.pack(fill=BOTH, expand=True)
# ======================================================
# LOAD REPORT WHEN WINDOW OPENS
# ======================================================

load_report()

# ======================================================
# START APPLICATION
# ======================================================

root.mainloop()