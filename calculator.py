import tkinter as tkin

# Create main window
root = tkin.Tk()
root.title("Python Calculator")
root.geometry("300x400")

# Entry field
enter = tkin.Entry(
    root,
    font=("Arial", 20),
    borderwidth=5,
    relief=tkin.RIDGE,
    justify="right"
)
enter.pack(fill="both", padx=10, pady=10)

# Functions
def click(value):
    enter.insert(tkin.END, value)

def clear():
    enter.delete(0, tkin.END)

def calculate():
    try:
        result = eval(enter.get())
        clear()
        enter.insert(tkin.END, result)
    except:
        clear()
        enter.insert(tkin.END, "Error")

# Buttons list
buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]

# Frame for buttons
frame = tkin.Frame(root)
frame.pack()

row = 0
col = 0

# Create buttons using loop
for button in buttons:
    if button == "=":
        b = tkin.Button(
            frame,
            text=button,
            width=5,
            height=2,
            font=("Arial", 14),
            command=calculate
        )
    else:
        b = tkin.Button(
            frame,
            text=button,
            width=5,
            height=2,
            font=("Arial", 14),
            command=lambda val=button: click(val)
        )

    b.grid(row=row, column=col, padx=5, pady=5)

    col += 1
    if col > 3:
        col = 0
        row += 1

# Clear button
clear_btn = tkin.Button(
    root,
    text="Clear",
    font=("Arial", 14),
    command=clear
)
clear_btn.pack(fill="both", padx=10, pady=10)

# Start the app
root.mainloop()
