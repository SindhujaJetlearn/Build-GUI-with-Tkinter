from tkinter import *

root = Tk()
root.title("My favorite Dishes")
root.geometry("300x250")

# Define a label for the list.
label = Label(root, text=" FOOD ITEMS")
label.pack()

# create listbox object
listbox = Listbox(root, height=10,width=15,bg="grey",activestyle='dotbox',font="Helvetica",fg="yellow")

listbox.insert(1, "Nachos")
listbox.insert(2, "Sandwich")
listbox.insert(3, "Burger")
listbox.insert(4, "Pizza")
listbox.insert(5, "Burrito")

listbox.pack()


root.mainloop()