from tkinter import *
from tkinter.ttk import *

def show_order():
    pizza = pizza_var.get()
    qty = qty_var.get()
    size = size_var.get()

    size_text = "Small" if size == "S" else "Medium" if size == "M" else "Large"
    result_label.config(text=f"You ordered {qty} {pizza} {size_text} Size Pizza(s)")

root = Tk()
root.title("Pizza App")

label1 = Label(root, text="Welcome to Pizza Hut")
label1.pack(pady=10)

main_frame = Frame(root)
main_frame.pack(pady=5)

label2 = Label(main_frame, text="Select your fav pizza: ")
label2.grid(row=0, column=0, sticky=W, padx=5, pady=2)

pizza_var = StringVar()
pizza = Combobox(main_frame, textvariable=pizza_var)
pizza['values'] = ("Veg Extravaganza", "Margherita", "Pepperoni")
pizza.current(0)
pizza.grid(row=0, column=1, pady=2)

label3 = Label(main_frame, text="Enter Quantity: ")
label3.grid(row=1, column=0, sticky=W, padx=5, pady=2)

qty_var = StringVar()
qty = Combobox(main_frame, textvariable=qty_var)
qty['values'] = tuple(str(i) for i in range(1, 11))
qty.current(0)
qty.grid(row=1, column=1, pady=2)

size_var = StringVar(value="S")
Radiobutton(main_frame, text="S", variable=size_var, value="S").grid(row=0, column=2, padx=10)
Radiobutton(main_frame, text="M", variable=size_var, value="M").grid(row=1, column=2, padx=10)
Radiobutton(main_frame, text="L", variable=size_var, value="L").grid(row=2, column=2, padx=10)

order_btn = Button(root, text="Order", command=show_order)
order_btn.pack(pady=10)

result_label = Label(root, text="")
result_label.pack()

root.mainloop()