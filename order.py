import os
import sqlite3
import tkinter as tk
from tkinter import messagebox

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "restaurant.db")

conn = sqlite3.connect(DB)

# add a total column the first time (older orders will have none)
columns = [row[1] for row in conn.execute("PRAGMA table_info(orders)")]
if "total" not in columns:
    conn.execute("ALTER TABLE orders ADD COLUMN total INTEGER")
    conn.commit()

menu = conn.execute("SELECT item_name, price FROM menu").fetchall()

root = tk.Tk()
root.title("Order Panel")

tk.Label(root, text="Enter quantity", font=("Arial", 14)).grid(row=0, column=0, columnspan=2, pady=10)

boxes = []
for i, (name, price) in enumerate(menu, start=1):
    tk.Label(root, text=f"{name} (Rs. {price})").grid(row=i, column=0, sticky="w", padx=10)
    box = tk.Spinbox(root, from_=0, to=20, width=5)
    box.grid(row=i, column=1, padx=10)
    boxes.append((name, price, box))

def submit_order():
    lines, total = [], 0
    for name, price, box in boxes:
        qty = box.get().strip()
        if not qty.isdecimal():
            messagebox.showerror("Error", f"Enter a valid quantity for {name}.")
            return
        qty = int(qty)
        if qty > 0:
            lines.append(f"{name} x {qty} = Rs. {price * qty}")
            total += price * qty

    if not lines:
        messagebox.showwarning("Order", "No items selected.")
        return

    conn.execute("INSERT INTO orders(items, total) VALUES (?, ?)", (", ".join(lines), total))
    conn.commit()
    messagebox.showinfo("Bill", "\n".join(lines) + f"\n\nTotal: Rs. {total}")

    for _, _, box in boxes:
        box.delete(0, tk.END)
        box.insert(0, "0")

def view_history():
    rows = conn.execute("SELECT id, items, total FROM orders ORDER BY id DESC LIMIT 10").fetchall()
    text = "\n\n".join(
        f"Order {oid}: {items}" + (f"\nTotal: Rs. {total}" if total is not None else "")
        for oid, items, total in rows
    )
    messagebox.showinfo("Last 10 Orders", text or "No orders yet.")

tk.Button(root, text="Generate Bill", command=submit_order).grid(row=len(menu) + 1, column=0, pady=10)
tk.Button(root, text="Order History", command=view_history).grid(row=len(menu) + 1, column=1, pady=10)

root.mainloop()
conn.close()
