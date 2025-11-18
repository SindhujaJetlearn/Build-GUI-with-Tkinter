from tkinter import *

def change_color(event):
    selected = listbox.curselection()
    if selected:
        color = listbox.get(selected)
        root.config(bg=color)

root = Tk()
root.title("Color Changer")
root.geometry("300x200")

listbox = Listbox(root)
listbox.pack(pady=20)


listbox.insert(END, "red")
listbox.insert(END, "green")
listbox.insert(END, "blue")
listbox.insert(END, "yellow")
listbox.insert(END, "purple")

listbox.bind("<<ListboxSelect>>", change_color)

root.mainloop()