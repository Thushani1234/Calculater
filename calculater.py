import tkinter as tk

# ---------- Window ----------
root = tk.Tk()
root.title("Smart Calculator")
root.geometry("300x420")
root.configure(bg="#0f172a")   # deep dark blue
root.resizable(False, False)

# ---------- Display ----------
display = tk.Entry(
    root,
    font=("Segoe UI", 22),
    bg="#020617",
    fg="white",
    bd=0,
    justify="right",
    insertbackground="white"
)
display.pack(fill="x", padx=12, pady=15, ipady=10)

# ---------- Functions ----------
def press(val):
    display.insert(tk.END, val)

def clear():
    display.delete(0, tk.END)

def backspace():
    display.delete(len(display.get()) - 1, tk.END)

def calculate():
    try:
        display.insert(0, eval(display.get()))
        display.delete(len(display.get()) - len(str(eval(display.get()))), tk.END)
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# ---------- Buttons ----------
frame = tk.Frame(root, bg="#0f172a")
frame.pack(expand=True, fill="both", padx=10, pady=10)

def btn(text, r, c, cmd, bg="#1e293b"):
    b = tk.Button(
        frame,
        text=text,
        font=("Segoe UI", 13),
        bg=bg,
        fg="white",
        bd=0,
        activebackground="#334155",
        command=cmd
    )
    b.grid(row=r, column=c, padx=4, pady=4, sticky="nsew")

# ---------- Layout ----------
buttons = [
    ('C', 0, 0, clear, "#ef4444"),
    ('⌫', 0, 1, backspace, "#f59e0b"),
    ('/', 0, 2, lambda: press('/'), "#6366f1"),
    ('*', 0, 3, lambda: press('*'), "#6366f1"),

    ('7', 1, 0, lambda: press('7')),
    ('8', 1, 1, lambda: press('8')),
    ('9', 1, 2, lambda: press('9')),
    ('-', 1, 3, lambda: press('-'), "#6366f1"),

    ('4', 2, 0, lambda: press('4')),
    ('5', 2, 1, lambda: press('5')),
    ('6', 2, 2, lambda: press('6')),
    ('+', 2, 3, lambda: press('+'), "#6366f1"),

    ('1', 3, 0, lambda: press('1')),
    ('2', 3, 1, lambda: press('2')),
    ('3', 3, 2, lambda: press('3')),
    ('=', 3, 3, calculate, "#22c55e"),

    ('0', 4, 0, lambda: press('0')),
    ('.', 4, 1, lambda: press('.'))
]

for b in buttons:
    btn(*b)

# ---------- Grid balance ----------
for i in range(5):
    frame.rowconfigure(i, weight=1)
for j in range(4):
    frame.columnconfigure(j, weight=1)

# ---------- Run ----------
root.mainloop()
