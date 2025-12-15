# Shop Sales Analyzer (GUI + Multi‑day Records)

Shop_Sales_Analyzer is a simple Python desktop application for small retail shops and distributors. It lets you enter daily item wise sales, automatically calculates total sales and profit or loss, highlights the highest and lowest selling items, and stores every day’s record in a JSON file so you can load and review previous days later. The app is built with Tkinter and is ideal as a beginner/intermediate student project to practice GUI development, lists, dictionaries, functions, and file handling.
A simple Python Tkinter application for small shops to record daily sales, calculate profit/loss, and store multiple days of data in a JSON file.

## Features

- Add multiple items for a given shop and date
- Calculate:
  - Total sale per item
  - Total daily sales
  - Total profit or loss
  - Highest and lowest sale item
- Save each day’s record to `sales_records.json`
- Load previous records by date
- Simple GUI using Tkinter

## Requirements

- Python 3.8 or later
- Tkinter (comes with standard Python on most systems)

## How to Run

```bash
cd src
python shop_sales_analyzer_gui.py
# or
python3 shop_sales_analyzer_gui.py