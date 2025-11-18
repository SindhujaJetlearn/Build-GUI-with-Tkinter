
from tkinter import *


root = Tk()
root.geometry("400x300")
root.title("Speed Calculator")

def Speed():

    distance = float(distance_e.get())
    time = float(time_e.get()) 
    total = distance/time
    total_label.config(text= f"Result: {total} km/hr")

distance_l = Label(root,text = 'Enter distance in km: ' ,font = ('calibri',15,'bold'),foreground = 'black')
distance_l.place(x=50,y=30)

distance_e = Entry(root,width = 10)
distance_e.place(x=250,y=30)

time_l = Label(root,text = 'Enter time in hours: ' ,font = ('calibri',15,'bold'),foreground= 'black')
time_l.place(x=50,y=60)

time_e = Entry(root,width = 10)
time_e.place(x=250,y=60)

btn = Button(root,text = 'Calculate',font = ('calibri',10,'bold'),bg = 'yellow',width =20,command = Speed)
btn.place(x=100,y = 100)


total_label = Label(root,text = "Result: ",font=('calibri',20,'bold'))
total_label.place(x=50,y=120)

root.mainloop()