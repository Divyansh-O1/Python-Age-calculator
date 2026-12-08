import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
from calendar import monthrange

# Main Window
root = tk.Tk()
root.title("Age Calculator")
root.geometry("430x520")
root.resizable(False, False)
root.configure(bg="#151B2B")

# Colors
BG = "#151B2B"
CARD = "#202A40"
ACCENT = "#6C63FF"
WHITE = "#FFFFFF"
GREY = "#AAB2C8"

# Heading
title = tk.Label(
    root,
    text="AGE CALCULATOR",
    font=("Arial", 23, "bold"),
    bg=BG,
    fg=WHITE
)
title.pack(pady=(35, 5))

subtitle = tk.Label(
    root,
    text="Discover how old you really are!",
    font=("Arial", 11),
    bg=BG,
    fg=GREY
)
subtitle.pack(pady=5)

# Input Card
card = tk.Frame(root, bg=CARD, padx=25, pady=25)
card.pack(padx=30, pady=25, fill="x")

tk.Label(
    card,
    text="Enter Your Date of Birth",
    font=("Arial", 13, "bold"),
    bg=CARD,
    fg=WHITE
).pack(pady=(0, 15))

# Date Input
entry = tk.Entry(
    card,
    font=("Arial", 14),
    justify="center",
    bg="#303B55",
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat"
)
entry.pack(fill="x", ipady=10)

entry.insert(0, "DD-MM-YYYY")

# Result Function
def calculate_age():
    try:
        dob = date.fromisoformat(
            "-".join(reversed(entry.get().strip().split("-")))
        )

        today = date.today()

        if dob > today:
            messagebox.showerror(
                "Invalid Date",
                "Date of birth cannot be in the future!"
            )
            return

        years = today.year - dob.year
        months = today.month - dob.month
        days = today.day - dob.day

        if days < 0:
            months -= 1
            previous_month = today.month - 1 or 12
            previous_year = today.year if today.month > 1 else today.year - 1
            days += monthrange(previous_year, previous_month)[1]

        if months < 0:
            years -= 1
            months += 12

        result.config(
            text=f"{years} Years  |  {months} Months  |  {days} Days"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter your DOB in DD-MM-YYYY format."
        )

# Calculate Button
btn = tk.Button(
    root,
    text="CALCULATE AGE",
    font=("Arial", 12, "bold"),
    bg=ACCENT,
    fg=WHITE,
    activebackground="#554CE0",
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    command=calculate_age
)
btn.pack(pady=10, ipadx=35, ipady=12)

# Result Section
tk.Label(
    root,
    text="YOUR AGE IS",
    font=("Arial", 11, "bold"),
    bg=BG,
    fg=GREY
).pack(pady=(20, 10))

result = tk.Label(
    root,
    text="-- Years  |  -- Months  |  -- Days",
    font=("Arial", 13, "bold"),
    bg=CARD,
    fg="#70E1C1",
    padx=15,
    pady=20
)
result.pack(padx=25, fill="x")

# Footer
tk.Label(
    root,
    text="Made with Python",
    font=("Arial", 9),
    bg=BG,
    fg=GREY
).pack(side="bottom", pady=15)

root.mainloop()