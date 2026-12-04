
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from database import create_tables
from expense import add_transaction, view_transactions
from budget import set_budget, get_budget, remaining_budget
from reports import get_monthly_summary


# Create database tables
create_tables()


# Main window
root = tk.Tk()
root.title("Personal Expense and Budget Tracker")
root.geometry("1000x650")
root.configure(bg="#f2f4f7")


# Heading
heading = tk.Label(
    root,
    text="Personal Expense and Budget Tracker",
    font=("Arial", 22, "bold"),
    bg="#263238",
    fg="white",
    pady=15
)
heading.pack(fill="x")


# Input frame
input_frame = tk.LabelFrame(
    root,
    text="Add New Transaction",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=15,
    bg="white"
)
input_frame.pack(fill="x", padx=20, pady=15)


# Transaction type
tk.Label(input_frame, text="Type:", bg="white").grid(row=0, column=0, padx=5, pady=8)

type_box = ttk.Combobox(
    input_frame,
    values=["Income", "Expense"],
    state="readonly",
    width=15
)
type_box.set("Expense")
type_box.grid(row=0, column=1, padx=5)


# Title
tk.Label(input_frame, text="Title:", bg="white").grid(row=0, column=2, padx=5)

title_entry = tk.Entry(input_frame, width=18)
title_entry.grid(row=0, column=3, padx=5)


# Category
tk.Label(input_frame, text="Category:", bg="white").grid(row=0, column=4, padx=5)

category_entry = tk.Entry(input_frame, width=18)
category_entry.grid(row=0, column=5, padx=5)


# Amount
tk.Label(input_frame, text="Amount:", bg="white").grid(row=1, column=0, padx=5, pady=8)

amount_entry = tk.Entry(input_frame, width=18)
amount_entry.grid(row=1, column=1, padx=5)


# Date
tk.Label(input_frame, text="Date (YYYY-MM-DD):", bg="white").grid(row=1, column=2, padx=5)

date_entry = tk.Entry(input_frame, width=18)
date_entry.insert(0, date.today().isoformat())
date_entry.grid(row=1, column=3, padx=5)


# Month
current_month = date.today().strftime("%Y-%m")


def refresh_data():
    month = month_entry.get().strip()

    if len(month) != 7 or month[4] != "-":
        messagebox.showerror("Invalid Month", "Enter month as YYYY-MM")
        return

    summary = get_monthly_summary(month)

    income_label.config(text=f"Income: Rs. {summary['income']:.2f}")
    expense_label.config(text=f"Expenses: Rs. {summary['expenses']:.2f}")
    savings_label.config(text=f"Savings: Rs. {summary['savings']:.2f}")

    budget = get_budget(month)
    remaining = remaining_budget(month)

    budget_label.config(text=f"Budget: Rs. {budget:.2f}")
    remaining_label.config(text=f"Remaining: Rs. {remaining:.2f}")

    for item in transaction_table.get_children():
        transaction_table.delete(item)

    for record in view_transactions():
        if record[5].startswith(month):
            transaction_table.insert("", "end", values=record)


# Add transaction function
def add_new_transaction():
    transaction_type = type_box.get()
    title = title_entry.get().strip()
    category = category_entry.get().strip()
    amount_text = amount_entry.get().strip()
    transaction_date = date_entry.get().strip()

    if not title or not category or not amount_text or not transaction_date:
        messagebox.showerror("Error", "Please fill in all fields")
        return

    try:
        amount = float(amount_text)

        if amount <= 0:
            raise ValueError

        date.fromisoformat(transaction_date)

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Enter a positive amount and a valid date (YYYY-MM-DD)"
        )
        return

    add_transaction(
        transaction_type,
        title,
        category,
        amount,
        transaction_date
    )

    title_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

    refresh_data()
    messagebox.showinfo("Success", "Transaction added successfully!")


# Add transaction button
tk.Button(
    input_frame,
    text="Add Transaction",
    command=add_new_transaction,
    bg="#1976d2",
    fg="white",
    padx=12
).grid(row=1, column=5, padx=5)


# Budget frame
budget_frame = tk.LabelFrame(
    root,
    text="Monthly Budget",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=10,
    bg="white"
)
budget_frame.pack(fill="x", padx=20, pady=5)


tk.Label(budget_frame, text="Month (YYYY-MM):", bg="white").pack(side="left")

month_entry = tk.Entry(budget_frame, width=12)
month_entry.insert(0, current_month)
month_entry.pack(side="left", padx=8)


tk.Label(budget_frame, text="Budget Amount:", bg="white").pack(side="left")

budget_entry = tk.Entry(budget_frame, width=15)
budget_entry.pack(side="left", padx=8)


def save_monthly_budget():
    month = month_entry.get().strip()

    try:
        amount = float(budget_entry.get())

        if amount <= 0:
            raise ValueError

        if len(month) != 7 or month[4] != "-":
            raise ValueError

        set_budget(month, amount)
        refresh_data()

        messagebox.showinfo("Success", "Monthly budget saved!")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid month and positive budget")


tk.Button(
    budget_frame,
    text="Save Budget",
    command=save_monthly_budget,
    bg="#388e3c",
    fg="white"
).pack(side="left", padx=10)


tk.Button(
    budget_frame,
    text="Refresh",
    command=refresh_data
).pack(side="left", padx=5)


# Summary frame
summary_frame = tk.Frame(root, bg="#f2f4f7")
summary_frame.pack(fill="x", padx=20, pady=12)


income_label = tk.Label(summary_frame, text="Income: Rs. 0",
                        font=("Arial", 12, "bold"), bg="#e8f5e9", padx=15, pady=12)
income_label.pack(side="left", expand=True, fill="x", padx=5)

expense_label = tk.Label(summary_frame, text="Expenses: Rs. 0",
                         font=("Arial", 12, "bold"), bg="#ffebee", padx=15, pady=12)
expense_label.pack(side="left", expand=True, fill="x", padx=5)

savings_label = tk.Label(summary_frame, text="Savings: Rs. 0",
                         font=("Arial", 12, "bold"), bg="#e3f2fd", padx=15, pady=12)
savings_label.pack(side="left", expand=True, fill="x", padx=5)


budget_label = tk.Label(summary_frame, text="Budget: Rs. 0",
                        font=("Arial", 11, "bold"), bg="white", padx=10, pady=10)
budget_label.pack(side="left", expand=True, fill="x", padx=5)

remaining_label = tk.Label(summary_frame, text="Remaining: Rs. 0",
                           font=("Arial", 11, "bold"), bg="white", padx=10, pady=10)
remaining_label.pack(side="left", expand=True, fill="x", padx=5)


# Transaction history
table_frame = tk.LabelFrame(
    root,
    text="Transaction History",
    font=("Arial", 12, "bold"),
    padx=10,
    pady=10,
    bg="white"
)
table_frame.pack(fill="both", expand=True, padx=20, pady=10)


columns = ("ID", "Type", "Title", "Category", "Amount", "Date")

transaction_table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

for column in columns:
    transaction_table.heading(column, text=column)
    transaction_table.column(column, width=130, anchor="center")

transaction_table.pack(fill="both", expand=True)


# Start application
refresh_data()
root.mainloop()
