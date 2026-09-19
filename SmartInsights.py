from tkinter import *
from tkinter import messagebox
import pymysql
import pandas as pd
import os

# ============================================
# DATABASE CONNECTION
# ============================================

def connect():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="Sharma_16@03",
        database="expense_tracker"
    )


# ============================================
# LOAD SMART INSIGHTS
# ============================================

def load_insights():

    try:

        conn = connect()
        cursor = conn.cursor()

        cursor.execute("""
        SELECT
        category,
        amount,
        payment_method
        FROM expense_details
        """)

        rows = cursor.fetchall()

        conn.close()

        if len(rows) == 0:
            messagebox.showinfo("Information", "No expense data found.")
            return

        df = pd.DataFrame(
            rows,
            columns=[
                "category",
                "amount",
                "payment_method"
            ]
        )

        df["amount"] = df["amount"].astype(float)

        # ==========================
        # TOTAL EXPENSE
        # ==========================

        total = df["amount"].sum()

        total_label.config(text=f"₹ {total:.2f}")

        # ==========================
        # AVERAGE
        # ==========================

        average = df["amount"].mean()

        average_label.config(text=f"₹ {average:.2f}")

        # ==========================
        # HIGHEST CATEGORY
        # ==========================

        category = (
            df.groupby("category")["amount"]
            .sum()
            .idxmax()
        )

        category_total = (
            df.groupby("category")["amount"]
            .sum()
            .max()
        )

        category_label.config(
            text=f"{category} (₹ {category_total:.2f})"
        )

        # ==========================
        # PAYMENT METHOD
        # ==========================

        payment = (
            df["payment_method"]
            .mode()[0]
        )

        payment_label.config(text=payment)

        # ==========================
        # SMART RECOMMENDATION
        # ==========================

        recommendation = ""

        if category == "Food":
            recommendation = (
                "Food is your highest expense.\n"
                "Try reducing restaurant spending."
            )

        elif category == "Travel":
            recommendation = (
                "Travel expenses are highest.\n"
                "Use public transport when possible."
            )

        elif category == "Shopping":
            recommendation = (
                "Shopping is your largest expense.\n"
                "Delay unnecessary purchases."
            )

        elif category == "Medical":
            recommendation = (
                "Medical expenses are high.\n"
                "Review insurance and recurring costs."
            )

        elif category == "Bills":
            recommendation = (
                "Bills make up most of your spending.\n"
                "Review electricity and internet usage."
            )

        elif category == "Entertainment":
            recommendation = (
                "Entertainment expenses are high.\n"
                "Set a monthly entertainment limit."
            )

        elif category == "Fuel":
            recommendation = (
                "Fuel costs are increasing.\n"
                "Plan trips to reduce fuel usage."
            )

        else:
            recommendation = (
                "Your spending is balanced.\n"
                "Keep tracking your expenses."
            )

        recommendation_label.config(text=recommendation)

    except Exception as e:

        messagebox.showerror("Error", str(e))


# ============================================
# REFRESH
# ============================================

def refresh():
    load_insights()


# ============================================
# BACK
# ============================================

def back():
    root.destroy()
    os.system("python Dashboard.py")


# ============================================
# WINDOW
# ============================================

root = Tk()

root.title("Smart Insights")

root.geometry("900x650")

root.configure(bg="#0B1F33")

# ============================================
# TITLE
# ============================================

Label(
    root,
    text="SMART EXPENSE INSIGHTS",
    font=("Arial",24,"bold"),
    bg="#0B1F33",
    fg="white"
).pack(pady=20)

main = Frame(root, bg="white", bd=3, relief=RIDGE)
main.pack(padx=20, pady=10, fill=BOTH, expand=True)

# ============================================
# LABELS
# ============================================

Label(main,text="Total Expense",font=("Arial",14,"bold"),bg="white").place(x=40,y=40)
total_label = Label(main,text="₹ 0.00",font=("Arial",16,"bold"),fg="green",bg="white")
total_label.place(x=260,y=40)

Label(main,text="Average Expense",font=("Arial",14,"bold"),bg="white").place(x=40,y=100)
average_label = Label(main,text="₹ 0.00",font=("Arial",16,"bold"),fg="blue",bg="white")
average_label.place(x=260,y=100)

Label(main,text="Highest Category",font=("Arial",14,"bold"),bg="white").place(x=40,y=160)
category_label = Label(main,text="",font=("Arial",16,"bold"),fg="red",bg="white")
category_label.place(x=260,y=160)

Label(main,text="Most Used Payment",font=("Arial",14,"bold"),bg="white").place(x=40,y=220)
payment_label = Label(main,text="",font=("Arial",16,"bold"),fg="purple",bg="white")
payment_label.place(x=260,y=220)

Label(main,text="Recommendation",font=("Arial",14,"bold"),bg="white").place(x=40,y=300)

recommendation_label = Label(
    main,
    text="",
    font=("Arial",14),
    bg="white",
    fg="#0B1F33",
    justify=LEFT,
    wraplength=700
)
recommendation_label.place(x=40,y=340)

Button(
    main,
    text="Refresh",
    width=15,
    bg="#1E90FF",
    fg="white",
    command=refresh
).place(x=180,y=520)

Button(
    main,
    text="Back",
    width=15,
    bg="red",
    fg="white",
    command=back
).place(x=380,y=520)

# ============================================
# LOAD DATA
# ============================================

load_insights()

root.mainloop()