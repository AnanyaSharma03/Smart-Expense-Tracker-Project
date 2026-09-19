import tkinter as tk
from tkinter import messagebox
import pymysql
import pandas as pd
import matplotlib.pyplot as plt
import os

# ================= DATABASE CONNECTION =================

def connect():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="Sharma_16@03",
        database="expense_tracker"
    )

# ================= LOAD DATA =================

def get_data():

    try:

        conn = connect()

        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                category,
                amount,
                expense_date,
                payment_method
            FROM expense_details
        """)

        rows = cursor.fetchall()

        columns = [
            "category",
            "amount",
            "expense_date",
            "payment_method"
        ]

        df = pd.DataFrame(rows, columns=columns)

        # Convert amount to float
        df["amount"] = df["amount"].astype(float)

        # Convert expense_date to datetime
        df["expense_date"] = pd.to_datetime(df["expense_date"])

        conn.close()

        return df

    except Exception as e:

        messagebox.showerror("Database Error", str(e))
        return None


# ================= PIE CHART =================

def category_pie():

    df = get_data()

    if df is None or df.empty:
        messagebox.showinfo("No Data", "No expense records found.")
        return

    # Convert amount to float
    df["amount"] = df["amount"].astype(float)

    data = df.groupby("category")["amount"].sum()

    plt.figure(figsize=(7, 7))

    plt.pie(
        data.values,
        labels=data.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Expense Distribution By Category")

    plt.tight_layout()

    plt.show()

# ================= BAR CHART =================

def category_bar():

    df = get_data()

    if df is None or df.empty:
        messagebox.showinfo("No Data", "No expense records found.")
        return

    df["amount"] = df["amount"].astype(float)

    data = df.groupby("category")["amount"].sum()

    plt.figure(figsize=(8,5))

    plt.bar(data.index, data.values)

    plt.title("Category Wise Expense")

    plt.xlabel("Category")

    plt.ylabel("Amount")

    plt.tight_layout()

    plt.show()

# ================= LINE CHART =================

def expense_line():

    df = get_data()

    if df is None or df.empty:
        messagebox.showinfo("No Data", "No expense records found.")
        return

    df["amount"] = df["amount"].astype(float)

    df["expense_date"] = pd.to_datetime(df["expense_date"])

    data = df.groupby("expense_date")["amount"].sum()

    plt.figure(figsize=(9,5))

    plt.plot(
        data.index,
        data.values,
        marker="o"
    )

    plt.title("Daily Expense Trend")

    plt.xlabel("Date")

    plt.ylabel("Amount")

    plt.xticks(rotation=30)

    plt.grid(True)

    plt.tight_layout()

    plt.show()

# ================= PAYMENT PIE =================

def payment_chart():

    df = get_data()

    if df is None or df.empty:
        messagebox.showinfo("No Data", "No expense records found.")
        return

    df["amount"] = df["amount"].astype(float)

    data = df.groupby("payment_method")["amount"].sum()

    plt.figure(figsize=(7,7))

    plt.pie(
        data.values,
        labels=data.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Payment Method Distribution")

    plt.tight_layout()

    plt.show()


# ================= BACK =================

def back():

    root.destroy()

    os.system("python Dashboard.py")


# ================= WINDOW =================

root = tk.Tk()

root.title("Expense Charts")

root.geometry("900x600")

root.configure(bg="#0B1F33")

# ================= TITLE =================

tk.Label(
    root,
    text="EXPENSE CHARTS",
    font=("Arial",24,"bold"),
    bg="#0B1F33",
    fg="white"
).pack(pady=20)

# ================= BUTTONS =================

tk.Button(
    root,
    text="Category Pie Chart",
    width=25,
    bg="#16A085",
    fg="white",
    font=("Arial",12,"bold"),
    command=category_pie
).pack(pady=10)

tk.Button(
    root,
    text="Category Bar Chart",
    width=25,
    bg="#2980B9",
    fg="white",
    font=("Arial",12,"bold"),
    command=category_bar
).pack(pady=10)

tk.Button(
    root,
    text="Expense Trend",
    width=25,
    bg="#8E44AD",
    fg="white",
    font=("Arial",12,"bold"),
    command=expense_line
).pack(pady=10)

tk.Button(
    root,
    text="Payment Method Chart",
    width=25,
    bg="#E67E22",
    fg="white",
    font=("Arial",12,"bold"),
    command=payment_chart
).pack(pady=10)

tk.Button(
    root,
    text="Back",
    width=25,
    bg="red",
    fg="white",
    font=("Arial",12,"bold"),
    command=back
).pack(pady=20)

root.mainloop()