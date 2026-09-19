from tkinter import messagebox
import pymysql

from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph
)

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import datetime
import os


# ==========================
# REGISTER FONT
# ==========================

font_name = "Helvetica"

try:
    windows_font = r"C:\Windows\Fonts\arial.ttf"

    if os.path.exists(windows_font):
        pdfmetrics.registerFont(TTFont("Arial", windows_font))
        font_name = "Arial"

except:
    pass


# ==========================
# EXPORT PDF
# ==========================

def export_pdf():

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

        conn.close()

        pdf = SimpleDocTemplate("Expense_Report.pdf")

        styles = getSampleStyleSheet()

        title_style = styles["Heading1"]
        title_style.fontName = font_name

        normal_style = styles["Normal"]
        normal_style.fontName = font_name

        elements = []

        elements.append(
            Paragraph(
                "SMART EXPENSE TRACKER REPORT",
                title_style
            )
        )

        elements.append(
            Paragraph(
                f"Generated on : {datetime.now().strftime('%d-%m-%Y %H:%M')}",
                normal_style
            )
        )

        elements.append(Paragraph("<br/>", normal_style))

        table_data = [[
            "ID",
            "Expense",
            "Category",
            "Amount (Rs.)",
            "Date",
            "Payment",
            "Description"
        ]]

        total = 0

        for row in rows:

            total += float(row[3])

            table_data.append([
                row[0],
                row[1],
                row[2],
                f"Rs. {float(row[3]):.2f}",
                str(row[4]),
                row[5],
                row[6]
            ])

        table = Table(table_data)

        table.setStyle(TableStyle([

            ("BACKGROUND", (0,0), (-1,0), colors.darkblue),

            ("TEXTCOLOR", (0,0), (-1,0), colors.white),

            ("GRID", (0,0), (-1,-1), 1, colors.black),

            ("BACKGROUND", (0,1), (-1,-1), colors.beige),

            ("FONTNAME", (0,0), (-1,-1), font_name),

            ("ALIGN", (0,0), (-1,-1), "CENTER"),

            ("BOTTOMPADDING", (0,0), (-1,0), 10)

        ]))

        elements.append(table)

        elements.append(Paragraph("<br/>", normal_style))

        elements.append(
            Paragraph(
                f"<b>Total Expense : Rs. {total:.2f}</b>",
                normal_style
            )
        )

        pdf.build(elements)

        messagebox.showinfo(
            "Success",
            "Expense_Report.pdf created successfully."
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )