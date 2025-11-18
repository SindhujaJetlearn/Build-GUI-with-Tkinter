from tkinter import *

root = Tk()
root.geometry("300x150")

w = Label(root, text='Chocos And IceCreams', font="50")
w.pack()

topframe = Frame(root)
topframe.pack()

b1_button = Button(topframe, text="Choco", fg="red",bg="beige")
b1_button.pack(side=LEFT,padx=5)

b2_button = Button(topframe, text="Dark Choco", fg="brown",bg="beige")
b2_button.pack(side=LEFT,padx=5)

b3_button = Button(topframe, text="White Choco", fg="blue",bg="beige")
b3_button.pack(side=LEFT,padx=5)

bottomframe = Frame(root)
bottomframe.pack(side=BOTTOM)

b4_button = Button(bottomframe, text="Pastry", fg="green",bg="yellow")
b4_button.pack(side=BOTTOM,pady=5)

b5_button = Button(bottomframe, text="Cake", fg="green",bg="pink")
b5_button.pack(side=BOTTOM,pady=5)

b6_button = Button(bottomframe, text="Tiramisu", fg="green",bg="cyan")
b6_button.pack(side=BOTTOM,pady=5)

root.mainloop()