from tkinter import *
from tkinter import ttk, messagebox
import pymysql
import os

# =====================================================
# DATABASE CONNECTION
# =====================================================

def connect():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="Sharma_16@03",
        database="expense_tracker"
    )

# =====================================================
# SHOW ALL EXPENSES
# =====================================================

def show_data():

    try:

        conn = connect()

        cursor = conn.cursor()

        cursor.execute("SELECT * FROM expense_details")

        rows = cursor.fetchall()

        expense_table.delete(*expense_table.get_children())

        for row in rows:
            expense_table.insert("", END, values=row)

        conn.close()

    except Exception as e:

        messagebox.showerror("Database Error", str(e))


# =====================================================
# SEARCH
# =====================================================

def search():

    category = category_box.get()
    date = date_entry.get()

    try:

        conn = connect()

        cursor = conn.cursor()

        if category != "" and date == "":

            cursor.execute(
                "SELECT * FROM expense_details WHERE category=%s",
                (category,)
            )

        elif category == "" and date != "":

            cursor.execute(
                "SELECT * FROM expense_details WHERE expense_date=%s",
                (date,)
            )

        elif category != "" and date != "":

            cursor.execute(
                """
                SELECT * FROM expense_details
                WHERE category=%s
                AND expense_date=%s
                """,
                (category, date)
            )

        else:

            cursor.execute("SELECT * FROM expense_details")

        rows = cursor.fetchall()

        expense_table.delete(*expense_table.get_children())

        for row in rows:

            expense_table.insert("", END, values=row)

        conn.close()

    except Exception as e:

        messagebox.showerror("Error", str(e))


# =====================================================
# REFRESH
# =====================================================

def refresh():

    category_box.set("")

    date_entry.delete(0, END)

    expense_table.selection_remove(expense_table.selection())
    clear_fields()

    show_data()


# =====================================================
# WINDOW
# =====================================================

root = Tk()

root.title("View Expenses")

root.geometry("1366x768")

root.configure(bg="#0B1F33")

root.resizable(False, False)


# =====================================================
# TITLE
# =====================================================

Label(
    root,
    text="VIEW EXPENSES",
    font=("Arial", 28, "bold"),
    bg="#0B1F33",
    fg="white"
).pack(pady=10)


# =====================================================
# SEARCH FRAME
# =====================================================

search_frame = Frame(root, bg="white", bd=3, relief=RIDGE)

search_frame.place(x=20, y=60, width=1325, height=80)

Label(
    search_frame,
    text="Category",
    bg="white",
    font=("Arial", 12)
).place(x=20, y=25)

category_box = ttk.Combobox(search_frame, width=18)

category_box["values"] = (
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

category_box.place(x=100, y=25)

Label(
    search_frame,
    text="Date",
    bg="white",
    font=("Arial", 12)
).place(x=300, y=25)

date_entry = Entry(search_frame, width=18)

date_entry.place(x=350, y=25)

Button(
    search_frame,
    text="Search",
    bg="green",
    fg="white",
    width=12,
    command=search
).place(x=520, y=20)

Button(
    search_frame,
    text="Refresh",
    bg="#1E90FF",
    fg="white",
    width=12,
    command=refresh
).place(x=650, y=20)


# =====================================================
# EDIT FRAME
# =====================================================

edit_frame = Frame(root, bg="white", bd=3, relief=RIDGE)

edit_frame.place(x=20, y=160, width=1325, height=180)

Label(edit_frame, text="Expense ID", bg="white",
      font=("Arial", 12)).place(x=20, y=20)

id_entry = Entry(edit_frame, width=15)

id_entry.place(x=120, y=20)

Label(edit_frame, text="Expense", bg="white",
      font=("Arial", 12)).place(x=250, y=20)

expense_entry = Entry(edit_frame, width=25)

expense_entry.place(x=330, y=20)

Label(edit_frame, text="Category", bg="white",
      font=("Arial", 12)).place(x=600, y=20)

category_edit = ttk.Combobox(edit_frame, width=20)

category_edit["values"] = (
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

category_edit.place(x=690, y=20)

Label(edit_frame, text="Amount", bg="white",
      font=("Arial", 12)).place(x=20, y=70)

amount_entry = Entry(edit_frame, width=15)

amount_entry.place(x=120, y=70)

Label(edit_frame, text="Date", bg="white",
      font=("Arial", 12)).place(x=250, y=70)

date_edit = Entry(edit_frame, width=25)

date_edit.place(x=330, y=70)

Label(edit_frame, text="Payment", bg="white",
      font=("Arial", 12)).place(x=600, y=70)

payment_box = ttk.Combobox(edit_frame, width=20)

payment_box["values"] = (
    "Cash",
    "UPI",
    "Debit Card",
    "Credit Card",
    "Net Banking"
)

payment_box.place(x=690, y=70)

Label(edit_frame, text="Description", bg="white",
      font=("Arial", 12)).place(x=20, y=120)

description = Entry(edit_frame, width=80)

description.place(x=120, y=120)


# =====================================================
# TABLE FRAME
# =====================================================

table_frame = Frame(root)

table_frame.place(x=20, y=360, width=1325, height=370)

scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)

scroll_y = Scrollbar(table_frame, orient=VERTICAL)

expense_table = ttk.Treeview(
    table_frame,
    columns=(
        "ID",
        "Expense",
        "Category",
        "Amount",
        "Date",
        "Payment",
        "Description"
    ),
    xscrollcommand=scroll_x.set,
    yscrollcommand=scroll_y.set
)

scroll_x.pack(side=BOTTOM, fill=X)

scroll_y.pack(side=RIGHT, fill=Y)

scroll_x.config(command=expense_table.xview)

scroll_y.config(command=expense_table.yview)

expense_table.heading("ID", text="ID")
expense_table.heading("Expense", text="Expense")
expense_table.heading("Category", text="Category")
expense_table.heading("Amount", text="Amount")
expense_table.heading("Date", text="Date")
expense_table.heading("Payment", text="Payment")
expense_table.heading("Description", text="Description")

expense_table["show"] = "headings"

expense_table.column("ID", width=80)
expense_table.column("Expense", width=180)
expense_table.column("Category", width=140)
expense_table.column("Amount", width=120)
expense_table.column("Date", width=120)
expense_table.column("Payment", width=150)
expense_table.column("Description", width=350)

expense_table.pack(fill=BOTH, expand=True)

# =====================================================
# CLEAR ALL FIELDS
# =====================================================

def clear_fields():

    id_entry.config(state="normal")

    id_entry.delete(0, END)
    expense_entry.delete(0, END)

    category_edit.set("")

    amount_entry.delete(0, END)

    date_edit.delete(0, END)

    payment_box.set("")

    description.delete(0, END)

    id_entry.config(state="disabled")


# =====================================================
# SELECT ROW FROM TREEVIEW
# =====================================================

def get_cursor(event=""):

    selected = expense_table.focus()

    if selected == "":
        return

    values = expense_table.item(selected, "values")

    if not values:
        return

    clear_fields()

    id_entry.config(state="normal")

    id_entry.insert(0, values[0])

    id_entry.config(state="disabled")

    expense_entry.insert(0, values[1])

    category_edit.set(values[2])

    amount_entry.insert(0, values[3])

    date_edit.insert(0, values[4])

    payment_box.set(values[5])

    description.insert(0, values[6])


# =====================================================
# UPDATE EXPENSE
# =====================================================

def update_expense():

    if id_entry.get() == "":

        messagebox.showwarning(
            "Warning",
            "Please select an expense first."
        )

        return

    try:

        conn = connect()

        cursor = conn.cursor()

        sql = """
        UPDATE expense_details
        SET
        expense_name=%s,
        category=%s,
        amount=%s,
        expense_date=%s,
        payment_method=%s,
        description=%s
        WHERE expense_id=%s
        """

        cursor.execute(sql,
        (
            expense_entry.get(),
            category_edit.get(),
            amount_entry.get(),
            date_edit.get(),
            payment_box.get(),
            description.get(),
            id_entry.get()
        ))

        conn.commit()

        conn.close()

        messagebox.showinfo(
            "Success",
            "Expense Updated Successfully!"
        )

        clear_fields()

        show_data()

    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )


# =====================================================
# DELETE EXPENSE
# =====================================================

def delete_expense():

    if id_entry.get() == "":

        messagebox.showwarning(
            "Warning",
            "Please select an expense first."
        )

        return

    answer = messagebox.askyesno(
        "Delete",
        "Do you really want to delete this expense?"
    )

    if answer == False:
        return

    try:

        conn = connect()

        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM expense_details WHERE expense_id=%s",
            (id_entry.get(),)
        )

        conn.commit()

        conn.close()

        messagebox.showinfo(
            "Success",
            "Expense Deleted Successfully!"
        )

        clear_fields()

        show_data()

    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )


# =====================================================
# BACK TO DASHBOARD
# =====================================================

def back():

    root.destroy()

    os.system("python Dashboard.py")


# =====================================================
# BUTTONS
# =====================================================

Button(
    edit_frame,
    text="Update",
    bg="green",
    fg="white",
    font=("Arial",11,"bold"),
    width=12,
    command=update_expense
).place(x=980, y=20)

Button(
    edit_frame,
    text="Delete",
    bg="red",
    fg="white",
    font=("Arial",11,"bold"),
    width=12,
    command=delete_expense
).place(x=980, y=70)

Button(
    edit_frame,
    text="Clear",
    bg="#1E90FF",
    fg="white",
    font=("Arial",11,"bold"),
    width=12,
    command=clear_fields
).place(x=1120, y=20)

Button(
    edit_frame,
    text="Back",
    bg="#FF8C00",
    fg="white",
    font=("Arial",11,"bold"),
    width=12,
    command=back
).place(x=1120, y=70)


expense_table.bind("<ButtonRelease-1>", get_cursor)

# =====================================================
# LOAD DATA WHEN WINDOW OPENS
# =====================================================

show_data()

root.mainloop()