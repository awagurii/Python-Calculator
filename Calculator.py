# ----Libraries----
import tkinter as tk

print("welcome to my first project :3")

# ----Command to run when you press a button----
def click(value):
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current + str(value))

# ----Woahhh Math----
def calculate():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# ----Clear Button----
def clear():
    display.delete(0, tk.END)

# ----Create Calculator Window----
root = tk.Tk()
root.title("Calculator")
root.resizable(False, False)

# ----Setup the Grid----
display = tk.Entry(root, font=("Arial", 20), justify="right")
display.grid(row=0, column=0, columnspan=4, padx=5, pady=5)

buttons = ["7", "8", "9", "/","4", "5", "6", "*","1", "2", "3", "-","0", ".", "=", "+"]

row = 1
col = 0

# ----Generate Buttons----
for button in buttons:
    if button == "=":
        cmd = calculate
    else:
        cmd = lambda b=button: click(b)
        
    tk.Button(root, text=button, width=5, height=2, font=("Arial", 16), command=cmd, bg="pink").grid(row=row, column=col, padx=2, pady=2)
    col += 1
    if col > 3:
        col = 0
        row += 1

# ----Clear Button----
tk.Button(root, text="C", width=22, height=2, font=("Arial", 16), command=clear, bg="pink").grid(row=5, column=0, columnspan=4, padx=2, pady=2)

root.mainloop()
