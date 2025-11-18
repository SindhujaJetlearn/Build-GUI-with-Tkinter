from tkinter import *
from tkinter import ttk

def show_selection():
    size = size_var.get()
    topping = topping_combo.get()
    result_label.config(text=f"You ordered a {size} pizza with {topping}.")

root = Tk()
root.title("Pizza Order App")
root.geometry("300x250")

size_var = StringVar()
size_var.set("Medium")

Label(root, text="Choose pizza size:").pack(anchor=W)

Radiobutton(root, text="Small", variable=size_var, value="Small").pack(anchor=W)
Radiobutton(root, text="Medium", variable=size_var, value="Medium").pack(anchor=W)
Radiobutton(root, text="Large", variable=size_var, value="Large").pack(anchor=W)

Label(root, text="Choose a topping:").pack(pady=(10, 0))

topping_combo = ttk.Combobox(root, values=["Cheese", "Pepperoni", "Mushrooms", "Olives", "Bacon"])
topping_combo.pack()
topping_combo.current(0)

Button(root, text="Place Order", command=show_selection).pack(pady=10)

result_label = Label(root, text="")
result_label.pack()

root.mainloop()