#lesson 20, 21, & 22

import tkinter as tk
from tkinter import messagebox, ttk  # import messagebox to alert user # ttk = themed tkinter
import matplotlib
import matplotlib.pyplot as plt

matplotlib.use("TkAgg")  # explicitly use the TkAgg (anti grain-geometry) backend. helps you diplay graphs over tkinter GUI

# Appliance Data
# list of appliances
appliances = ["TV", "Fridge", "Washing Machine", "Computer", "Fan", "AC", "Food Processor", "Microwave", "WiFi"]

# watt usage of each appliance
wattage = {
    "TV": 100,
    "Fridge": 150,
    "Washing Machine": 500,
    "Computer": 200,
    "Fan": 75,
    "AC": 1500,
    "Food Processor": 300,
    "Microwave": 1200,
    "WiFi": 20
}

cost_per_kWh = 0.13

states = {
    "California": 5.5,
    "Texas": 6.0,
    "Florida": 5.0,
    "New York": 4.0,
    "Illinois": 4.5,
    "Arizona": 6.5,
    "Nevada": 6.0,
    "Colorado": 5.5,
    "Georgia": 4.5,
    "Alaska": 0,
    "Washington": 3.5
}

# main window
root = tk.Tk()  # creates main window
root.title("Energy Usage & Solar Savings Calculator")
root.geometry("1000x800")
root.configure(bg="#6ebcf0")

# title
title = tk.Label(
    root,
    text="Grade 5-6 Energy Calculator",
    font=("Helvetica", 18, "bold"),
    bg="#538ee1",
    fg="white"
)
title.place(x=300, y=10)

# frame for appliance inputs
input_frame = tk.LabelFrame(
    root,
    text="Appliance Selection & Usage (hrs/day)",
    font=("Arial", 12, "bold"),
    bg="#83b5fb",
    fg="white"
)
input_frame.place(x=30, y=60, width=450, height=450)

# dictionaries to store checkbox variable and entry boxes
selected_vars = {}
entries = {}

# creates entry boxes and checkboxes
for i, app in enumerate(appliances):
    var = tk.IntVar()

    chk = tk.Checkbutton(
        input_frame,
        text=app,
        variable=var,
        bg="#70b5ff",
        font=("Arial", 10),
        fg="white"
    )
    chk.place(x=10, y=10 + i * 40)

    ent = tk.Entry(input_frame, width=6, font=("Arial", 10), bg="#83c5ee", fg="black")
    ent.place(x=200, y=10 + i * 40)
    ent.insert(0, "0")

    selected_vars[app] = var
    entries[app] = ent

# calculate button
btn = tk.Button(
    root,
    text="🔍 Calculate",
    command=lambda: calculate(), #lambda is a small function to use for short term operations
    bg="#14a420",
    fg="white",
    font=("Arial", 12, "bold"),
    padx=10,
    pady=5
)
btn.place(x=550, y=450)

#reset button
reset_btn = tk.Button(root, text="Reset", command=lambda: [tree.delete(*tree.get_children()), result_textbox.delete("1.0", tk.END), [entries[a].delete(0, tk.END) or entries[a].insert(0, "0") for a in appliances], [selected_vars[a].set(0) for a in appliances]], bg="red", fg="white", font=("Arial", 12, "bold"))
reset_btn.place(x=700, y=455)

# Treeview(table) for appliance data

# frame to hold treeview
tree_frame = tk.LabelFrame(
    root,
    text="📊 Appliance-wise Energy & Cost",
    font=("Arial", 12, "bold"),
    bg="#79b9fa",
    fg="white"
)
tree_frame.place(x=500, y=150, width=460, height=250)

# creates columns
tree = ttk.Treeview(
    tree_frame,
    columns=("Appliance", "Usage", "Energy", "Cost"),
    show="headings",
    height=9
)

# creates column headings
tree.heading("Appliance", text="Appliance")
tree.heading("Usage", text="Usage (hrs/day)")
tree.heading("Energy", text="Energy (kWh/day)")
tree.heading("Cost", text="Cost ($/day)")

# column widths
tree.column("Appliance", width=100)
tree.column("Usage", width=100)
tree.column("Energy", width=120)
tree.column("Cost", width=100)

tree.place(x=0, y=0, width=445, height=220)

# scrollbar for treeview
tree_scroll = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=tree_scroll.set)
tree_scroll.place(x=445, y=0, height=220)

# Summary frame
result_frame = tk.LabelFrame(
    root,
    text="📈 Summary & Suggestions",
    font=("Arial", 12, "bold"),
    bg="#6083f9",
    fg="white"
)
result_frame.place(x=30, y=530, width=930, height=230)

# scrollable text area
text_frame = tk.Frame(result_frame, bg="white")
text_frame.place(x=10, y=10, width=900, height=190)

scrollbar = tk.Scrollbar(text_frame)
scrollbar.pack(side='right', fill='y')

result_textbox = tk.Text(
    text_frame, # where textbox is crerated
    font=("Arial", 11),
    yscrollcommand=scrollbar.set,
    wrap='word' #keeps words within textbox an on same line
)
result_textbox.pack(side='left', fill='both', expand=True) #

scrollbar.config(command=result_textbox.yview)

# calculation logic
def calculate():
    tree.delete(*tree.get_children()) # deleting everything old and creating new copies
    result_textbox.delete("1.0", tk.END)

    selected_appliances = [
        app for app in appliances if selected_vars[app].get() == 1 #checks which check boxes are check(have a value of 1)
    ]

    if not selected_appliances:
        messagebox.showwarning("No Appliance Selected", "Please select at least one appliance.")
        return

    try:
        usage_hours = {
            app: float(entries[app].get()) for app in selected_appliances
        }

        energy_consumed = {
            app: round((wattage[app] * usage_hours[app]) / 1000, 2)
            for app in selected_appliances
        }

        cost = {
            app: round(energy_consumed[app] * cost_per_kWh, 2)
            for app in selected_appliances
        }

        daily = round(sum(energy_consumed.values()), 2)

        panel_output = 0.3 * states[selected_state.get()]
        solar_energy = round(panel_output * 1.5, 2)

        saved_kwh = min(daily, solar_energy)
        saved_money = round(saved_kwh * cost_per_kWh, 2)

        panel_cost = 250
        installation_cost = 500
        total_cost = panel_cost + installation_cost

        if saved_money > 0:
            break_even = round(total_cost / saved_money, 1)
        else:
            messagebox.showwarning("No Savings Possible", "This type of solar energy model is not suitable for the selected region due to low sunllight hours.")
            return

        for app in selected_appliances:
            tree.insert("", "end", values=(app, usage_hours[app], energy_consumed[app], f"${cost[app]:.2f}"))

        result_text = f"""
📌 Daily Energy Usage: {daily} kWh

🔋 Solar Energy Generated (Suggested Panels = {panel_output}): {solar_energy} kWh

____________________________________________________________________________________

✅ Savings if Solar is Used:

- Daily Savings: {saved_kwh} kWh | ${saved_money}

- Monthly Savings: {round(saved_kwh * 30, 2)} kWh | ${round(saved_money * 30, 2)}

- Yearly Savings: {round(saved_kwh * 365, 2)} kWh | ${round(saved_money * 365, 2)}

____________________________________________________________________________________

💰 Break-even Time: {break_even} years

💸 Total Solar Setup Cost: ${total_cost}
"""

        result_textbox.insert(tk.END, result_text)

        # plot
        labels = selected_appliances
        yearly_costs = [round(cost[app] * 365, 2) for app in labels]

        total_energy = sum(energy_consumed.values())

        solar_energy_share = {
            app: (energy_consumed[app] / total_energy) * solar_energy if total_energy > 0 else 0
            for app in labels
        }

        solar_savings = [
            round(min(energy_consumed[app], solar_energy_share[app]) * cost_per_kWh * 365, 2)
            for app in labels
        ]

        net_cost = [
            round(yearly_costs[i] - solar_savings[i], 2)
            for i in range(len(labels))
        ]

        plt.figure(figsize=(10, 6))
        x = range(len(labels))
        bar_width = 0.35

        plt.bar(x, yearly_costs, width=bar_width, label='Yearly Electricity Cost ($)')
        plt.bar([i + bar_width for i in x], net_cost, width=bar_width, label='Cost After Solar Savings ($)')

        plt.xticks([i + bar_width / 2 for i in x], labels, rotation=45)
        plt.title("Yearly Cost: Electricity vs Solar Offset")
        plt.legend()
        plt.tight_layout()
        plt.grid(axis='y')
        plt.show()

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers for all usage fields.")

#state dropdown
# saves data to use in calculate() later
selected_state = tk.StringVar()
state_label = tk.Label(
    root,
    text="Select Your State:",
    bg="#599ed3",
    fg="white",
    font=("Helvetica", 12, "bold")
)
state_label.place(x=520, y=60)
state_dropdown = tk.OptionMenu(root, selected_state, *states.keys())
state_dropdown.place(x=700, y=55)

def toggle_theme():
    if root["bg"] == "#6ebcf0":
        root.configure(bg="#1a237e")
        title.config(bg="#1a237e, fg=white")

    else:
        root.configure(bg="#6ebcf0")
        title.config(bg="#538ee1", fg="white")

theme_btn = tk.Button(root, text="Toggle Theme", command=toggle_theme, font=("Arial", 10))
theme_btn.place(x=850, y=10)

# runs all the code
root.mainloop()