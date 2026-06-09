from tkinter import *
import sqlite3

# connect database
conn = sqlite3.connect("restaurant.db")

cur = conn.cursor()

# add item function
def add_item():

    item = item_entry.get()
    cur.execute(
        "INSERT INTO menu(item_name, price) VALUES(?, ?)",
        (item)
    )

    conn.commit()

    print("Item Added Successfully!")

# main window
root = Tk()

root.title("Admin Panel")

root.geometry("400x300")

# item label
item_label = Label(
    root,
    text="Enter Item Name"
)

item_label.pack()

# item entry
item_entry = Entry(root)

item_entry.pack()

# add button
add_button = Button(
    root,
    text="Add Item",
    command=add_item
)

add_button.pack(pady=10)

# run window
root.mainloop()

# close database
conn.close()