import os
import sqlite3
import tkinter as tk
from tkinter import messagebox

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "restaurant.db")

def add_item():
    name = name_entry.get().strip()
    price = price_entry.get().strip()
    if not name or not price.isdecimal() or int(price) <= 0:
        messagebox.showerror("Error", "Enter a name and a whole-number price above 0.")
        return
    conn = sqlite3.connect(DB)
    conn.execute("INSERT INTO menu(item_name, price) VALUES (?, ?)", (name, int(price)))
    conn.commit()
    conn.close()
    name_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)
    messagebox.showinfo("Success", "Item added.")

root = tk.Tk()
root.title("Admin Panel")
root.geometry("400x300")
tk.Label(root, text="Item name").pack()
name_entry = tk.Entry(root)
name_entry.pack()
tk.Label(root, text="Price").pack()
price_entry = tk.Entry(root)
price_entry.pack()
tk.Button(root, text="Add Item", command=add_item).pack(pady=10)
root.mainloop()
