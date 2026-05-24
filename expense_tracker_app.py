import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import date

DATA_FILE = "expenses.json"

CATEGORIES = ["Food", "Travel", "Shopping", "Bills", "Health", "Education", "Other"]

BG_COLOR = "#1e1e2e"
CARD_COLOR = "#2a2a3e"
ACCENT = "#7c6af7"
ACCENT2 = "#f7756c"
TEXT_WHITE = "#ffffff"
TEXT_GRAY = "#a0a0b0"
SUCCESS = "#56d4a0"
ROW_ODD = "#252535"
ROW_EVEN = "#2a2a3e"

def load_expenses():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)

class ExpenseTrackerApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker — CRUD App")
        self.root.geometry("950x650")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(True, True)

        self.expenses = load_expenses()
        self.selected_index = -1

        self._build_header()
        self._build_form()
        self._build_table()
        self._build_summary()

        self.refresh_table()

    def _build_header(self):
        header = tk.Frame(self.root, bg=ACCENT, pady=14)
        header.pack(fill="x")

        tk.Label(
            header,
            text="Expense Tracker",
            font=("Georgia", 22, "bold"),
            bg=ACCENT,
            fg=TEXT_WHITE
        ).pack(side="left", padx=24)

        tk.Label(
            header,
            text="Full CRUD Desktop App | Python Tkinter",
            font=("Courier", 10),
            bg=ACCENT,
            fg="#d0ccff"
        ).pack(side="right", padx=24)

    def _build_form(self):
        form_frame = tk.Frame(self.root, bg=CARD_COLOR, pady=14, padx=20)
        form_frame.pack(fill="x", padx=16, pady=(12, 0))

        tk.Label(
            form_frame,
            text="Add / Edit Expense",
            font=("Georgia", 13, "bold"),
            bg=CARD_COLOR,
            fg=TEXT_WHITE
        ).grid(row=0, column=0, columnspan=6, sticky="w", pady=(0,10))

        tk.Label(
            form_frame,
            text="Description",
            bg=CARD_COLOR,
            fg=TEXT_GRAY,
            font=("Courier", 9)
        ).grid(row=1, column=0, sticky="w")

        self.desc_var = tk.StringVar()

        tk.Entry(
            form_frame,
            textvariable=self.desc_var,
            width=22,
            bg="#13131f",
            fg=TEXT_WHITE,
            insertbackground=TEXT_WHITE,
            relief="flat",
            font=("Courier", 11)
        ).grid(row=2, column=0, padx=(0,10), ipady=6)

        tk.Label(
            form_frame,
            text="Amount (Rs.)",
            bg=CARD_COLOR,
            fg=TEXT_GRAY,
            font=("Courier", 9)
        ).grid(row=1, column=1, sticky="w")

        self.amount_var = tk.StringVar()

        tk.Entry(
            form_frame,
            textvariable=self.amount_var,
            width=14,
            bg="#13131f",
            fg=TEXT_WHITE,
            insertbackground=TEXT_WHITE,
            relief="flat",
            font=("Courier", 11)
        ).grid(row=2, column=1, padx=(0,10), ipady=6)

        tk.Label(
            form_frame,
            text="Category",
            bg=CARD_COLOR,
            fg=TEXT_GRAY,
            font=("Courier", 9)
        ).grid(row=1, column=2, sticky="w")

        self.cat_var = tk.StringVar(value=CATEGORIES[0])

        cat_menu = ttk.Combobox(
            form_frame,
            textvariable=self.cat_var,
            values=CATEGORIES,
            state="readonly",
            width=13,
            font=("Courier", 11)
        )

        cat_menu.grid(row=2, column=2, padx=(0,10), ipady=4)

        tk.Label(
            form_frame,
            text="Date (YYYY-MM-DD)",
            bg=CARD_COLOR,
            fg=TEXT_GRAY,
            font=("Courier", 9)
        ).grid(row=1, column=3, sticky="w")

        self.date_var = tk.StringVar(value=str(date.today()))

        tk.Entry(
            form_frame,
            textvariable=self.date_var,
            width=16,
            bg="#13131f",
            fg=TEXT_WHITE,
            insertbackground=TEXT_WHITE,
            relief="flat",
            font=("Courier", 11)
        ).grid(row=2, column=3, padx=(0,16), ipady=6)

        self.add_btn = tk.Button(
            form_frame,
            text="Add",
            bg=ACCENT,
            fg=TEXT_WHITE,
            font=("Courier", 10, "bold"),
            relief="flat",
            padx=14,
            pady=6,
            cursor="hand2",
            command=self.add_expense
        )

        self.add_btn.grid(row=2, column=4, padx=(0,8))

        self.update_btn = tk.Button(
            form_frame,
            text="Update",
            bg="#f7a825",
            fg="#1e1e2e",
            font=("Courier", 10, "bold"),
            relief="flat",
            padx=14,
            pady=6,
            cursor="hand2",
            command=self.update_expense,
            state="disabled"
        )

        self.update_btn.grid(row=2, column=5, padx=(0,8))

        self.clear_btn = tk.Button(
            form_frame,
            text="Clear",
            bg=CARD_COLOR,
            fg=TEXT_GRAY,
            font=("Courier", 10),
            relief="flat",
            padx=14,
            pady=6,
            cursor="hand2",
            command=self.clear_form
        )

        self.clear_btn.grid(row=2, column=6)

    def _build_table(self):
        table_frame = tk.Frame(self.root, bg=BG_COLOR)
        table_frame.pack(fill="both", expand=True, padx=16, pady=10)

        search_frame = tk.Frame(table_frame, bg=BG_COLOR)
        search_frame.pack(fill="x", pady=(0, 8))

        tk.Label(
            search_frame,
            text="Search:",
            bg=BG_COLOR,
            fg=TEXT_GRAY,
            font=("Courier", 10)
        ).pack(side="left")

        self.search_var = tk.StringVar()
        self.search_var.trace("w", lambda *a: self.refresh_table())

        tk.Entry(
            search_frame,
            textvariable=self.search_var,
            width=28,
            bg="#13131f",
            fg=TEXT_WHITE,
            insertbackground=TEXT_WHITE,
            relief="flat",
            font=("Courier", 11)
        ).pack(side="left", padx=8, ipady=5)

        tk.Button(
            search_frame,
            text="Delete Selected",
            bg=ACCENT2,
            fg=TEXT_WHITE,
            font=("Courier", 10, "bold"),
            relief="flat",
            padx=14,
            pady=5,
            cursor="hand2",
            command=self.delete_expense
        ).pack(side="right")

        columns = ("No.", "Description", "Amount (Rs.)", "Category", "Date")

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Custom.Treeview",
            background=ROW_ODD,
            foreground=TEXT_WHITE,
            fieldbackground=ROW_ODD,
            rowheight=32,
            font=("Courier", 10)
        )

        style.configure(
            "Custom.Treeview.Heading",
            background=ACCENT,
            foreground=TEXT_WHITE,
            font=("Courier", 10, "bold"),
            relief="flat"
        )

        style.map(
            "Custom.Treeview",
            background=[("selected", ACCENT)]
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            style="Custom.Treeview",
            selectmode="browse"
        )

        self.tree.heading("No.", text="No.")
        self.tree.heading("Description", text="Description")
        self.tree.heading("Amount (Rs.)", text="Amount (Rs.)")
        self.tree.heading("Category", text="Category")
        self.tree.heading("Date", text="Date")

        self.tree.column("No.", width=50, anchor="center")
        self.tree.column("Description", width=280, anchor="w")
        self.tree.column("Amount (Rs.)", width=130, anchor="center")
        self.tree.column("Category", width=130, anchor="center")
        self.tree.column("Date", width=130, anchor="center")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

    def _build_summary(self):
        self.summary_frame = tk.Frame(
            self.root,
            bg=CARD_COLOR,
            pady=10,
            padx=20
        )

        self.summary_frame.pack(fill="x", padx=16, pady=(0, 12))

        self.total_label = tk.Label(
            self.summary_frame,
            text="Total: Rs. 0.00",
            font=("Georgia", 13, "bold"),
            bg=CARD_COLOR,
            fg=SUCCESS
        )

        self.total_label.pack(side="left")

        self.count_label = tk.Label(
            self.summary_frame,
            text=" | Entries: 0",
            font=("Courier", 11),
            bg=CARD_COLOR,
            fg=TEXT_GRAY
        )

        self.count_label.pack(side="left")

    def add_expense(self):
        desc = self.desc_var.get().strip()
        amount = self.amount_var.get().strip()
        cat = self.cat_var.get()
        dt = self.date_var.get().strip()

        if not desc:
            messagebox.showwarning("Missing Field", "Please enter a description.")
            return

        if not amount:
            messagebox.showwarning("Missing Field", "Please enter an amount.")
            return

        try:
            amount = float(amount)

            if amount <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror("Invalid Amount", "Amount must be positive.")
            return

        new_expense = {
            "description": desc,
            "amount": round(amount, 2),
            "category": cat,
            "date": dt
        }

        self.expenses.append(new_expense)

        save_expenses(self.expenses)

        self.refresh_table()
        self.clear_form()

        messagebox.showinfo("Success", f"Expense '{desc}' added successfully!")

    def refresh_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        keyword = self.search_var.get().strip().lower()

        total = 0
        count = 0

        for i, exp in enumerate(self.expenses):

            if keyword and keyword not in exp["description"].lower() and keyword not in exp["category"].lower():
                continue

            total += exp["amount"]
            count += 1

            tag = "odd" if count % 2 == 0 else "even"

            self.tree.insert(
                "",
                "end",
                iid=str(i),
                tags=(tag,),
                values=(
                    count,
                    exp["description"],
                    f"Rs. {exp['amount']:.2f}",
                    exp["category"],
                    exp["date"]
                )
            )

        self.tree.tag_configure("odd", background=ROW_ODD)
        self.tree.tag_configure("even", background=ROW_EVEN)

        self.total_label.config(text=f"Total: Rs. {total:.2f}")
        self.count_label.config(text=f" | Entries: {count}")

    def update_expense(self):
        if self.selected_index == -1:
            messagebox.showwarning("No Selection", "Please select a row to update.")
            return

        desc = self.desc_var.get().strip()
        amount = self.amount_var.get().strip()
        cat = self.cat_var.get()
        dt = self.date_var.get().strip()

        if not desc or not amount:
            messagebox.showwarning("Missing Field", "Fill all fields.")
            return

        try:
            amount = float(amount)

            if amount <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror("Invalid Amount", "Amount must be positive.")
            return

        self.expenses[self.selected_index] = {
            "description": desc,
            "amount": round(amount, 2),
            "category": cat,
            "date": dt
        }

        save_expenses(self.expenses)

        self.refresh_table()
        self.clear_form()

        messagebox.showinfo("Updated", "Expense updated successfully!")

    def delete_expense(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning("No Selection", "Please select a row to delete.")
            return

        index = int(selected[0])

        name = self.expenses[index]["description"]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Delete expense '{name}'?"
        )

        if confirm:
            self.expenses.pop(index)

            save_expenses(self.expenses)

            self.refresh_table()
            self.clear_form()

            messagebox.showinfo("Deleted", f"'{name}' deleted successfully!")

    def on_row_select(self, event):
        selected = self.tree.selection()

        if not selected:
            return

        self.selected_index = int(selected[0])

        exp = self.expenses[self.selected_index]

        self.desc_var.set(exp["description"])
        self.amount_var.set(str(exp["amount"]))
        self.cat_var.set(exp["category"])
        self.date_var.set(exp["date"])

        self.update_btn.config(state="normal")

    def clear_form(self):
        self.desc_var.set("")
        self.amount_var.set("")
        self.cat_var.set(CATEGORIES[0])
        self.date_var.set(str(date.today()))

        self.selected_index = -1

        self.update_btn.config(state="disabled")

        self.tree.selection_remove(self.tree.selection())

if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTrackerApp(root)
    root.mainloop()