import tkinter as tk
from tkinter import messagebox
import json
import os


current_items = []

DATA_FILE = "sales_records.json"





def calculate_total_sales(items_list):
    
    total = 0
    for item in items_list:
        total = total + item["total_sale"]
    return total



def calculate_total_profit(items_list):
    total_profit = 0
    for item in items_list:
        total_profit = total_profit + item["profit"]
    return total_profit



def find_highest_lowest_item(items_list):
    if len(items_list) == 0:
        return None, None

    highest_item = items_list[0]
    lowest_item = items_list[0]

    for item in items_list[1:]:
        if item["total_sale"] > highest_item["total_sale"]:
            highest_item = item
        if item["total_sale"] < lowest_item["total_sale"]:
            lowest_item = item

    return highest_item, lowest_item



def update_items_text():
    items_text.delete("1.0", tk.END)

    if len(current_items) == 0:
        items_text.insert(tk.END, "Abhi koi item add nahi hua.\n")
        return

    for idx, item in enumerate(current_items, start=1):
        line = f"{idx}. {item['name']} | Qty: {item['qty']} | Sale/Unit: {item['sale_price']} | Total: {round(item['total_sale'], 2)}\n"
        items_text.insert(tk.END, line)


def add_item():
    name = entry_item_name.get().strip()
    qty_str = entry_qty.get().strip()
    sale_str = entry_sale_price.get().strip()
    cost_str = entry_cost_price.get().strip()

    # basic validation
    if name == "" or qty_str == "" or sale_str == "" or cost_str == "":
        messagebox.showerror("Error", "Please tamam item fields fill karein.")
        return

    try:
        qty = int(qty_str)
        sale_price = float(sale_str)
        cost_price = float(cost_str)
    except ValueError:
        messagebox.showerror("Error", "Quantity, sale price aur cost price numbers honi chahiyen.")
        return

    if qty <= 0:
        messagebox.showerror("Error", "Quantity 0 se zyada honi chahiye.")
        return

    # calculations
    total_sale = qty * sale_price
    profit_per_unit = sale_price - cost_price
    total_profit = profit_per_unit * qty

    item_record = {
        "name": name,
        "qty": qty,
        "sale_price": sale_price,
        "cost_price": cost_price,
        "total_sale": total_sale,
        "profit": total_profit
    }

    current_items.append(item_record)

    update_items_text()

    entry_item_name.delete(0, tk.END)
    entry_qty.delete(0, tk.END)
    entry_sale_price.delete(0, tk.END)
    entry_cost_price.delete(0, tk.END)


def show_report():
    if len(current_items) == 0:
        messagebox.showwarning("Report", "Report banane ke liye kam az kam 1 item add karein.")
        return

    shop_name = entry_shop_name.get().strip()
    sale_date = entry_date.get().strip()

    if shop_name == "" or sale_date == "":
        messagebox.showerror("Error", "Shop ka naam aur date lazmi fill karein.")
        return

    total_sales = calculate_total_sales(current_items)
    total_profit = calculate_total_profit(current_items)

    if total_profit > 0:
        status = "PROFIT"
    elif total_profit < 0:
        status = "LOSS"
    else:
        status = "NO PROFIT NO LOSS"

    highest_item, lowest_item = find_highest_lowest_item(current_items)

    report_lines = []
    report_lines.append("=========== DAILY REPORT ===========")
    report_lines.append(f"Shop: {shop_name}")
    report_lines.append(f"Date: {sale_date}")
    report_lines.append("------------------------------------")
    report_lines.append("Items Detail:")

    for item in current_items:
        line = f"- {item['name']} | Qty: {item['qty']} | Sale/Unit: {item['sale_price']} | Total: {round(item['total_sale'], 2)}"
        report_lines.append(line)

    report_lines.append("------------------------------------")
    report_lines.append(f"Total Sales Amount: {round(total_sales, 2)}")
    report_lines.append(f"Total Profit/Loss: {round(total_profit, 2)} => {status}")

    if highest_item is not None:
        report_lines.append("")
        report_lines.append("Sab se zyada sale wala item:")
        report_lines.append(f"Item: {highest_item['name']} | Total Sale: {round(highest_item['total_sale'], 2)}")

        report_lines.append("")
        report_lines.append("Sab se kam sale wala item:")
        report_lines.append(f"Item: {lowest_item['name']} | Total Sale: {round(lowest_item['total_sale'], 2)}")

    report_lines.append("====================================")

    full_report = "\n".join(report_lines)

    
    report_text.delete("1.0", tk.END)
    report_text.insert(tk.END, full_report)



def save_day_record():
    if len(current_items) == 0:
        messagebox.showwarning("Save", "Save karne ke liye kam az kam 1 item add karein.")
        return

    shop_name = entry_shop_name.get().strip()
    sale_date = entry_date.get().strip()

    if shop_name == "" or sale_date == "":
        messagebox.showerror("Error", "Shop ka naam aur date lazmi fill karein.")
        return

    
    day_record = {
        "shop_name": shop_name,
        "date": sale_date,
        "items": current_items
    }

    
    data = {"records": []}

    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
        except Exception:
            data = {"records": []}

    data["records"].append(day_record)

    try:
        with open(DATA_FILE, "w") as f:
            json.dump(data, f, indent=4)
        messagebox.showinfo("Save", "Record successfully save ho gaya (multiple days file me).")
    except Exception as e:
        messagebox.showerror("Error", f"File save nahi ho saki.\nDetail: {e}")


def load_day_record():
    sale_date = entry_date.get().strip()

    if sale_date == "":
        messagebox.showerror("Error", "Load karne ke liye date likhen (DD-MM-YYYY).")
        return

    if not os.path.exists(DATA_FILE):
        messagebox.showwarning("Load", "Abhi tak koi record file me save hi nahi hua.")
        return

    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
    except Exception as e:
        messagebox.showerror("Error", f"File read nahi ho saki.\nDetail: {e}")
        return

    records = data.get("records", [])

    found_record = None
    for rec in records:
        if rec.get("date") == sale_date:
            found_record = rec
            break

    if found_record is None:
        messagebox.showinfo("Load", "Is date ka koi record nahi mila.")
        return

    global current_items
    current_items = found_record.get("items", [])

    entry_shop_name.delete(0, tk.END)
    entry_shop_name.insert(0, found_record.get("shop_name", ""))

    update_items_text()

    report_text.delete("1.0", tk.END)

    messagebox.showinfo("Load", "Record load ho gaya. Ab report button se dubara report dekh sakte hain.")


def new_day():
    global current_items
    current_items = []  

    entry_shop_name.delete(0, tk.END)
    entry_date.delete(0, tk.END)

    entry_item_name.delete(0, tk.END)
    entry_qty.delete(0, tk.END)
    entry_sale_price.delete(0, tk.END)
    entry_cost_price.delete(0, tk.END)

    items_text.delete("1.0", tk.END)
    report_text.delete("1.0", tk.END)

    items_text.insert(tk.END, "Naya din start ho gaya, ab items add karein.\n")

root = tk.Tk()
root.title("Shop Sales Analyzer - GUI Version")
root.geometry("800x600")  

frame_top = tk.Frame(root)
frame_top.pack(pady=10)

label_shop_name = tk.Label(frame_top, text="Shop ka naam:")
label_shop_name.grid(row=0, column=0, padx=5, pady=5, sticky="e")
entry_shop_name = tk.Entry(frame_top, width=30)
entry_shop_name.grid(row=0, column=1, padx=5, pady=5)

label_date = tk.Label(frame_top, text="Date (DD-MM-YYYY):")
label_date.grid(row=1, column=0, padx=5, pady=5, sticky="e")
entry_date = tk.Entry(frame_top, width=30)
entry_date.grid(row=1, column=1, padx=5, pady=5)

frame_items = tk.Frame(root)
frame_items.pack(pady=10)

label_item_name = tk.Label(frame_items, text="Item Name")
label_item_name.grid(row=0, column=0, padx=5)
label_qty = tk.Label(frame_items, text="Qty")
label_qty.grid(row=0, column=1, padx=5)
label_sale_price = tk.Label(frame_items, text="Sale/Unit")
label_sale_price.grid(row=0, column=2, padx=5)
label_cost_price = tk.Label(frame_items, text="Cost/Unit")
label_cost_price.grid(row=0, column=3, padx=5)

entry_item_name = tk.Entry(frame_items, width=20)
entry_item_name.grid(row=1, column=0, padx=5, pady=5)
entry_qty = tk.Entry(frame_items, width=10)
entry_qty.grid(row=1, column=1, padx=5, pady=5)
entry_sale_price = tk.Entry(frame_items, width=10)
entry_sale_price.grid(row=1, column=2, padx=5, pady=5)
entry_cost_price = tk.Entry(frame_items, width=10)
entry_cost_price.grid(row=1, column=3, padx=5, pady=5)

btn_add_item = tk.Button(frame_items, text="Add Item", command=add_item)
btn_add_item.grid(row=1, column=4, padx=10, pady=5)

frame_list = tk.Frame(root)
frame_list.pack(pady=10, fill="both", expand=True)

label_items = tk.Label(frame_list, text="Aaj ke items:")
label_items.pack(anchor="w")

items_text = tk.Text(frame_list, height=10)
items_text.pack(fill="both", expand=True)

frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

btn_new_day = tk.Button(frame_buttons, text="New Day", width=15, command=new_day)
btn_new_day.grid(row=0, column=0, padx=5)

btn_save = tk.Button(frame_buttons, text="Save Day Record", width=15, command=save_day_record)
btn_save.grid(row=0, column=1, padx=5)

btn_load = tk.Button(frame_buttons, text="Load Day Record", width=15, command=load_day_record)
btn_load.grid(row=0, column=2, padx=5)

btn_report = tk.Button(frame_buttons, text="Show Report", width=15, command=show_report)
btn_report.grid(row=0, column=3, padx=5)

frame_report = tk.Frame(root)
frame_report.pack(pady=10, fill="both", expand=True)

label_report = tk.Label(frame_report, text="Daily Report:")
label_report.pack(anchor="w")

report_text = tk.Text(frame_report, height=10)
report_text.pack(fill="both", expand=True)

items_text.insert(tk.END, "Naya din start ho gaya, pehle shop ka naam aur date likhen, phir items add karein.\n")

root.mainloop()