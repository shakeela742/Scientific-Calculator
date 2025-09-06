import tkinter as tk
import math

# Global variables
expression = ""
memory = 0
history = []

# Update display
def press(key):
    global expression
    expression += str(key)
    equation.set(expression)

# Evaluate the expression
def equalpress():
    global expression, history
    try:
        expr = expression.replace('^', '**').replace('√', 'math.sqrt')
        expr = expr.replace('π', 'math.pi').replace('e', 'math.e')
        
        # Handle factorial
        while '!' in expr:
            i = expr.find('!')
            num = ''
            j = i - 1
            while j >= 0 and (expr[j].isdigit() or expr[j] == '.'):
                num = expr[j] + num
                j -= 1
            expr = expr[:j+1] + f'math.factorial({num})' + expr[i+1:]
        
        # Trig functions in degrees
        expr = expr.replace('math.sin(', 'math.sin(math.radians(')
        expr = expr.replace('math.cos(', 'math.cos(math.radians(')
        expr = expr.replace('math.tan(', 'math.tan(math.radians(')
        
        result = str(eval(expr, {"math": math}))
        equation.set(result)
        history.append(f"{expression} = {result}")
        expression = result
        update_history()
    except:
        equation.set("Error")
        expression = ""

# Clear all
def clear():
    global expression
    expression = ""
    equation.set("")

# Backspace
def backspace():
    global expression
    expression = expression[:-1]
    equation.set(expression)

# Memory functions
def memory_add():
    global memory
    try:
        memory += float(equation.get())
    except:
        pass

def memory_subtract():
    global memory
    try:
        memory -= float(equation.get())
    except:
        pass

def memory_recall():
    global expression
    expression += str(memory)
    equation.set(expression)

def memory_clear():
    global memory
    memory = 0

# Update history panel
def update_history():
    history_text.delete("1.0", tk.END)
    for item in history[-10:]:
        history_text.insert(tk.END, item + "\n")

# Handle keyboard input
def key_press(event):
    if event.char.isdigit() or event.char in '+-*/.%()^':
        press(event.char)
    elif event.keysym == 'Return':
        equalpress()
    elif event.keysym == 'BackSpace':
        backspace()

# Main window
window = tk.Tk()
window.title("Scientific Calculator with Memory & History")
window.geometry("500x700")
window.resizable(False, False)

expression = ""
equation = tk.StringVar()

# Input field
input_field = tk.Entry(window, textvariable=equation, font=("Arial", 24), justify='right', bd=5, relief="ridge")
input_field.grid(row=0, column=0, columnspan=6, ipadx=8, ipady=15, padx=10, pady=10, sticky="nsew")

# History panel
history_text = tk.Text(window, height=5, width=30, font=("Arial", 12))
history_text.grid(row=1, column=0, columnspan=6, padx=5, pady=5, sticky="nsew")
history_text.config(state=tk.NORMAL)

# Buttons layout
buttons = [
    ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('/', 2, 3), ('C', 2, 4), ('←', 2, 5),
    ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('*', 3, 3), ('%', 3, 4), ('^', 3, 5),
    ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('-', 4, 3), ('(', 4, 4), (')', 4, 5),
    ('0', 5, 0), ('.', 5, 1), ('=', 5, 2), ('+', 5, 3), ('√', 5, 4), ('!', 5, 5),
    ('sin', 6, 0), ('cos', 6, 1), ('tan', 6, 2), ('log', 6, 3), ('ln', 6, 4), ('e^x', 6, 5),
    ('π', 7, 0), ('e', 7, 1), ('M+', 7, 2), ('M-', 7, 3), ('MR', 7, 4), ('MC', 7, 5)
]

# Create buttons
for (text, row, col) in buttons:
    if text == "=":
        b = tk.Button(window, text=text, width=7, height=3, command=equalpress, bg="lightgreen")
    elif text == "C":
        b = tk.Button(window, text=text, width=7, height=3, command=clear, bg="lightcoral")
    elif text == "←":
        b = tk.Button(window, text=text, width=7, height=3, command=backspace, bg="lightblue")
    elif text == "√":
        b = tk.Button(window, text=text, width=7, height=3, command=lambda: press('√'), bg="orange")
    elif text == "!":
        b = tk.Button(window, text=text, width=7, height=3, command=lambda: press('!'), bg="pink")
    elif text in ('sin', 'cos', 'tan', 'log'):
        b = tk.Button(window, text=text, width=7, height=3, command=lambda t=text: press(f'math.{t}('), bg="yellow")
    elif text == 'ln':
        b = tk.Button(window, text=text, width=7, height=3, command=lambda: press('math.log('), bg="yellow")
    elif text == 'e^x':
        b = tk.Button(window, text=text, width=7, height=3, command=lambda: press('math.exp('), bg="yellow")
    elif text == 'π':
        b = tk.Button(window, text=text, width=7, height=3, command=lambda: press('π'), bg="lightgray")
    elif text == 'e':
        b = tk.Button(window, text=text, width=7, height=3, command=lambda: press('e'), bg="lightgray")
    elif text == 'M+':
        b = tk.Button(window, text=text, width=7, height=3, command=memory_add, bg="lightcyan")
    elif text == 'M-':
        b = tk.Button(window, text=text, width=7, height=3, command=memory_subtract, bg="lightcyan")
    elif text == 'MR':
        b = tk.Button(window, text=text, width=7, height=3, command=memory_recall, bg="lightcyan")
    elif text == 'MC':
        b = tk.Button(window, text=text, width=7, height=3, command=memory_clear, bg="lightcyan")
    else:
        b = tk.Button(window, text=text, width=7, height=3, command=lambda t=text: press(t))
    b.grid(row=row, column=col, padx=3, pady=3, sticky="nsew")

# Make layout responsive
for i in range(8):
    window.grid_rowconfigure(i, weight=1)
for i in range(6):
    window.grid_columnconfigure(i, weight=1)

# Bind keyboard
window.bind("<Key>", key_press)

window.mainloop()
