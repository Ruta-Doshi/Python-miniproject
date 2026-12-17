# Restaurant Management System

A desktop application for managing a restaurant menu, taking orders and generating bills, built as a Python mini project.

## Features
- Add menu items with prices
- Order multiple items with quantities
- Automatic bill calculation
- View the last 10 orders
- Command-line tool to view, rename and delete menu items

## Technologies Used
- Python
- Tkinter
- SQLite

## Project Files
- `main.py`: main window
- `admin.py`: add menu items
- `order.py`: take orders and generate bills
- `change.py`: edit the menu from the terminal
- `database.py`: create the database tables
- `restaurant.db`: SQLite database

## How to Run
1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run `python database.py` to create any missing tables.
4. Run `python main.py`.

To edit the menu from the terminal, run `python change.py`.

On Windows, you can use `py` instead of `python`.

## About
Maintained by Ruta Doshi. Originally developed as a two-person college mini project.
