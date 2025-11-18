from tkinter import *
import tkinter.font as font

root = Tk()
root.geometry("500x200")
root.title("calculator")

#frame = Frame(root)

output = Label(root)
output.grid(column=0, row=5)

def speed():
    d=int(distance.get())
    t=int(tt.get())
    s=d/t
    output.config(text="Speed(km/h): " +str(s))

inputtitle = Label(root, text="speed calculator")
inputtitle.grid(row=0, column=0)

inputconfirm = Button(root, text="confirm", fg="black", bg="light green", command = speed)
inputconfirm.grid(column=0, row=4)

dlabel = Label(root, text = "Distance: ")
dlabel.grid(column=0, row=2)
distance = Entry(root)
distance.grid(column=1, row=2)

ttlabel = Label(root, text = "Time Taken: ")
ttlabel.grid(column=0, row=3)
tt = Entry(root)
tt.grid(column=1, row=3)


root.mainloop()