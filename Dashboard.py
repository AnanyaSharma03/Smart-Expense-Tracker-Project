from tkinter import *
from ExportExcel import export_excel
from ExportPDF import export_pdf
from tkinter import messagebox
import os

root = Tk()

# ================= Window =================

window_width = 1366
window_height = 768

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)

root.geometry(f"{window_width}x{window_height}+{x}+{y}")
root.title("Smart Expense Tracker Dashboard")
root.configure(bg="#EAF2F8")
root.resizable(False, False)

# ================= Header =================

header = Frame(root, bg="#0B1F33", height=70)
header.pack(fill=X)

title = Label(
    header,
    text="SMART EXPENSE TRACKER",
    font=("Arial", 24, "bold"),
    bg="#0B1F33",
    fg="white"
)
title.pack(pady=15)

# ================= Left Menu =================

menu = Frame(root, bg="#102A43", width=250)
menu.pack(side=LEFT, fill=Y)

Label(
    menu,
    text="MENU",
    bg="#102A43",
    fg="white",
    font=("Arial", 18, "bold")
).pack(pady=20)

# ================= Main Area =================

main = Frame(root, bg="#EAF2F8")
main.pack(side=LEFT, fill=BOTH, expand=True)

# ================= Dashboard Cards =================

card1 = Frame(main, bg="#2ECC71", width=220, height=120)
card1.place(x=60, y=40)

Label(card1,
      text="Today's Expense",
      font=("Arial", 14, "bold"),
      bg="#2ECC71",
      fg="white").pack(pady=15)

Label(card1,
      text="₹0.00",
      font=("Arial", 22, "bold"),
      bg="#2ECC71",
      fg="white").pack()

card2 = Frame(main, bg="#3498DB", width=220, height=120)
card2.place(x=340, y=40)

Label(card2,
      text="Monthly Expense",
      font=("Arial", 14, "bold"),
      bg="#3498DB",
      fg="white").pack(pady=15)

Label(card2,
      text="₹0.00",
      font=("Arial", 22, "bold"),
      bg="#3498DB",
      fg="white").pack()

card3 = Frame(main, bg="#E67E22", width=220, height=120)
card3.place(x=620, y=40)

Label(card3,
      text="Budget Left",
      font=("Arial", 14, "bold"),
      bg="#E67E22",
      fg="white").pack(pady=15)

Label(card3,
      text="₹0.00",
      font=("Arial", 22, "bold"),
      bg="#E67E22",
      fg="white").pack()

# ================= Functions =================

def add_expense():
    root.destroy()
    os.system("python AddExpense.py")

def view_expense():
    root.destroy()
    os.system("python ViewExpense.py")

def reports():
    root.destroy()
    os.system("python Reports.py")

def charts():
    root.destroy()
    os.system("python Charts.py")

def smart_insights():
    root.destroy()
    os.system("python SmartInsights.py")

def logout():

    answer = messagebox.askyesno(
        "Logout",
        "Are you sure you want to logout?"
    )

    if answer:
        root.destroy()
        os.system("python LoginPage.py")

# ================= Menu Buttons =================

Button(menu,
       text="Add Expense",
       font=("Arial", 13, "bold"),
       bg="#1ABC9C",
       fg="white",
       width=18,
       command=add_expense).pack(pady=8)

Button(menu,
       text="View Expenses",
       font=("Arial", 13, "bold"),
       bg="#2980B9",
       fg="white",
       width=18,
       command=view_expense).pack(pady=8)

Button(menu,
       text="Reports",
       font=("Arial", 13, "bold"),
       bg="#8E44AD",
       fg="white",
       width=18,
       command=reports).pack(pady=8)

Button(menu,
       text="Charts",
       font=("Arial", 13, "bold"),
       bg="#D35400",
       fg="white",
       width=18,
       command=charts).pack(pady=8)

Button(menu,
       text="Smart Insights",
       font=("Arial", 13, "bold"),
       bg="#16A085",
       fg="white",
       width=18,
       command=smart_insights).pack(pady=8)
Button(
       menu,
       text="Export Excel",
       font=("Arial", 13, "bold"),
       bg="#27AE60",
       fg="white",
       width=18,
       command=export_excel
).pack(pady=8)

Button(
       menu,
       text="Export PDF",
       font=("Arial",13,"bold"),
       bg="#8E44AD",
       fg="white",
       width=18,
       command=export_pdf
).pack(pady=8)

Button(menu,
       text="Logout",
       font=("Arial", 13, "bold"),
       bg="red",
       fg="white",
       width=18,
       command=logout).pack(pady=25)



# ================= Welcome Message =================

Label(
    main,
    text="Welcome to Smart Expense Tracker",
    font=("Arial", 22, "bold"),
    bg="#EAF2F8",
    fg="#0B1F33"
).place(x=60, y=200)

Label(
    main,
    text="Use the menu on the left to manage your expenses.",
    font=("Arial", 14),
    bg="#EAF2F8",
    fg="black"
).place(x=60, y=250)

footer = Label(
    root,
    text="Smart Expense Tracker © 2026 | Developed using Python, Tkinter & MySQL",
    bg="#0B1F33",
    fg="white",
    font=("Arial",10)
)

footer.pack(side=BOTTOM, fill=X)

root.mainloop()

