import os
import subprocess
import sys
import tkinter as tk

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def open_panel(filename):
    subprocess.Popen([sys.executable, os.path.join(BASE_DIR, filename)], cwd=BASE_DIR)

root = tk.Tk()
root.title("Restaurant Management System")
root.geometry("400x300")

tk.Label(root, text="Restaurant Management System", font=("Arial", 16)).pack(pady=20)
tk.Button(root, text="Admin Panel", width=20, height=2,
          command=lambda: open_panel("admin.py")).pack(pady=10)
tk.Button(root, text="Order Panel", width=20, height=2,
          command=lambda: open_panel("order.py")).pack(pady=10)

root.mainloop()
