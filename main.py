from tkinter import *
import subprocess
import sys

# open admin panel
def open_admin():

    subprocess.Popen([sys.executable, "admin.py"])

# open order panel
def open_order():

    subprocess.Popen([sys.executable, "order.py"])

# create main window
root = Tk()

root.title("Restaurant Management System")

root.geometry("400x300")

# heading
heading = Label(
    root,
    text="Restaurant Management System",
    font=("Arial", 16)
)

heading.pack(pady=20)

# admin button
admin_button = Button(
    root,
    text="Admin Panel",
    width=20,
    height=2,
    command=open_admin
)

admin_button.pack(pady=10)

# order button
order_button = Button(
    root,
    text="Order Panel",
    width=20,
    height=2,
    command=open_order
)

order_button.pack(pady=10)

# run main window
root.mainloop()
