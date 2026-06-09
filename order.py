import tkinter as tk
import sqlite3

# create window
root = tk.Tk()

root.title("Order Panel")

root.geometry("400x500")

# connect database
conn = sqlite3.connect("restaurant.db")

cur = conn.cursor()

# get menu items
cur.execute("SELECT item_name FROM menu")

items = cur.fetchall()

# store checkbox variables
vars_list = []

item_list = []

# heading
heading = tk.Label(
    root,
    text="Select Items",
    font=("Arial", 14)
)

heading.pack(pady=10)

# create checkboxes
for item in items:

    var = tk.IntVar()

    cb = tk.Checkbutton(
        root,
        text=item[0],
        variable=var
    )

    cb.pack(anchor="w")

    vars_list.append(var)

    item_list.append(item[0])

# submit order
def submit_order():

    selected_items = []

    for i in range(len(vars_list)):

        if vars_list[i].get() == 1:

            selected_items.append(item_list[i])

    if selected_items:

        order_text = ", ".join(selected_items)

        conn = sqlite3.connect("restaurant.db")

        cur = conn.cursor()

        cur.execute(
            "INSERT INTO orders(items) VALUES(?)",
            (order_text,)
        )

        conn.commit()

        conn.close()

        print("Order Saved Successfully!")

    else:

        print("No items selected!")

# view history
def view_history():

    conn = sqlite3.connect("restaurant.db")

    cur = conn.cursor()

    cur.execute("SELECT * FROM orders")

    data = cur.fetchall()

    print("\n----- ORDER HISTORY -----")

    for row in data:

        print(row)

    conn.close()

# submit button
submit_button = tk.Button(
    root,
    text="Submit Order",
    command=submit_order
)

submit_button.pack(pady=10)

# history button
history_button = tk.Button(
    root,
    text="View Order History",
    command=view_history
)

history_button.pack(pady=5)

# run window
root.mainloop()