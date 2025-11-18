from tkinter import *
from tkinter.ttk import *

root = Tk()
root.geometry("750x550")
root.title("Order SmartPhones")

def purchase():
    newGUI.destroy()
    thank_you_window = Tk()
    thank_you_window.geometry("500x300")
    thank_you_window.title("Order Confirmation")
    Label(thank_you_window,text="✅ Thank You for Your Purchase!", font=("Arial", 20, "bold")).pack(pady=20)
    Label(thank_you_window,text="Thank you for shopping with us!", font=("Arial", 14)).pack(pady=10)
    thank_you_window.mainloop()

def next():
    global newGUI
    newGUI = Tk()
    newGUI.geometry("600x350")
    newGUI.title("Shopping Cart")

    Label(newGUI, text="Shopping Cart", font=("Arial", 18, "bold")).pack(pady=20)

    Label(newGUI, text="Product: iPhone 16", font=("Arial", 14)).place(x=50, y=60)
    Label(newGUI, text="Cost: €1299", font=("Arial", 14)).place(x=50, y=90)

    Label(newGUI, text="Choose Color:", font=("Arial", 14)).place(x=50, y=120)
    color_menu = OptionMenu(newGUI, color_var, "Titanium Blue", "Space Black", "Silver", "Natural Titanium")
    color_menu.place(x=200, y=120)

    Label(newGUI, text="Choose Storage:", font=("Arial", 14)).place(x=50, y=160)
    storage_menu = OptionMenu(newGUI, storage_var, "128GB", "256GB", "512GB", "1TB")
    storage_menu.place(x=200, y=160)

    Label(newGUI, text="Quantity:", font=("Arial", 14)).place(x=50, y=200)
    quantity = Entry(newGUI, width=5)
    quantity.place(x=140, y=200)

    purchase_button = Button(newGUI, text="Purchase", command=purchase)
    purchase_button.place(x=250, y=250)

    newGUI.mainloop()

color_var = StringVar()
color_var.set("Titanium Blue")

storage_var = StringVar()
storage_var.set("256GB")

iphone_label = Label(root, text="Order the latest and greatest!", font=("Arial", 36, "bold"))
iphone_label.place(x=50, y=80)

iphone_emoji_label = Label(root, text="📱", font=("Arial", 200, "bold"))
iphone_emoji_label.place(x=100, y=180)

iphone_text = Label(root, text="iPhone 16", font=("Arial", 45, "bold"))
iphone_text.place(x=350, y=200)

built_text = Label(root, text="Built for Apple Intelligence.", font=("Arial", 20, "bold"))
built_text.place(x=350, y=280)

buy = Button(root, text="Buy", command=next, width=10)
buy.place(x=350, y=320)

root.mainloop()