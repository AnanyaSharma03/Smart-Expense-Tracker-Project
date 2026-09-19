from tkinter import messagebox
import pymysql
from openpyxl import Workbook

def export_excel():

    try:

        conn = pymysql.connect(
            host="localhost",
            user="root",
            password="Sharma_16@03",
            database="expense_tracker"
        )

        cursor = conn.cursor()

        cursor.execute("""
        SELECT
        expense_id,
        expense_name,
        category,
        amount,
        expense_date,
        payment_method,
        description
        FROM expense_details
        """)

        rows = cursor.fetchall()

        wb = Workbook()

        ws = wb.active

        ws.title = "Expense Report"

        headings = [
            "Expense ID",
            "Expense Name",
            "Category",
            "Amount (₹)",
            "Expense Date",
            "Payment Method",
            "Description"
        ]

        ws.append(headings)

        for row in rows:
            ws.append(row)

        wb.save("Expense_Report.xlsx")

        conn.close()

        messagebox.showinfo(
            "Success",
            "Expense_Report.xlsx created successfully."
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )