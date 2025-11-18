from tkinter import *
import tkinter.messagebox

root = Tk()
root.geometry("1000x1000")
root.title("quiz app")

def right():
    tkinter.messagebox.showinfo("you got it right", "wow you got it right")

def wrong():
    tkinter.messagebox.showinfo("you got it wrong", "wow you got it wrong")

apptitle = Label(root,text="Quiz", font="bold, 25")
apptitle.pack(pady=2)

question = Label(root,text="what is old tall and brown", font = "bold, 20")
question.pack(pady=5)

q1answer1 = Button(root,text="a tree", command=right)
q1answer1.place(x=300, y=125)

q1answer2 = Button(root,text="a car", command=wrong)
q1answer2.place(x=400, y=125)

q1answer3 = Button(root, text="a cucumber",command=wrong)
q1answer3.place(x=500, y=125)

q1answer4 = Button(root, text="a calculator",command=wrong)
q1answer4.place(x=600, y=125)

question2 = Label(root,text="what is made of metal \n has wheels and can move in any direction", font="bold, 20")
question2.place(x=140, y=200)

q2answer1 = Button(root,text="a car", command=wrong)
q2answer1.place(x=300, y=325)

q2answer2 = Button(root, text="a plane", command=right)
q2answer2.place(x=400, y=325)

q2answer3 = Button(root, text="a tree", command=wrong)
q2answer3.place(x=500, y=325)

q2answer4 = Button(root, text="paper", command=wrong)
q2answer4.place(x=600, y=325)

question3 = Label(root,text="who is nintendo's mascot?", font="bold, 20")
question3.place(x=275, y=500)

q3answer1 = Button(root,text="astrobot", command=wrong)
q2answer1.place(x=300, y=625)

q3answer2 = Button(root, text="mario", command=right)
q3answer2.place(x=400, y=625)

q3answer3 = Button(root, text="sonic", command=wrong)
q3answer3.place(x=500, y=625)

q3answer4 = Button(root, text="doomslayer", command=wrong)
q3answer4.place(x=600, y=625)

root.mainloop()