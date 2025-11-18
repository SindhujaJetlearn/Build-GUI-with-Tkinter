from tkinter import *

root = Tk()
root.geometry("400x300")
root.title("Calculator")

def Add():
    num1 = float(num1_e.get())
    num2 = float(num2_e.get())
    total = num1+num2 
    total_label.config(text= "Result: "+str(total))


def Substract():
    num1 = float(num1_e.get())
    num2 = float(num2_e.get())
    total = num1-num2 
    total_label.config(text= "Result: "+str(total))


def Mult():
    num1 = float(num1_e.get())
    num2 = float(num2_e.get())
    total = num1*num2 
    total_label.config(text= "Result: "+str(total))


def Div():
    num1 = float(num1_e.get())
    num2 = float(num2_e.get())
    total = num1/num2 
    total_label.config(text= "Result: "+str(total))


num1 = Label(root,text = 'Enter a number : ',font = ('calibri',15,'bold'),foreground= 'black')
num1.place(x = 50,y=30)

num1_e = Entry(root,width = 10)
num1_e.place(x=200,y=40)

num2 = Label(root,text = 'Enter a number : ',font=('calibri',15,'bold'),fg = 'black')
num2.place(x=50,y=60)

num2_e = Entry(root,width = 10)
num2_e.place(x=200,y=70)


add = Button(root,text = '+',font=('calibri',20,'bold'),bg = 'yellow',width = 3,command = Add)
add.place(x=50,y=100)

minus = Button(root, text = '-',font = ('calibri',20,'bold'),bg = 'yellow',width = 3,command = Substract)
minus.place(x=120,y=100)

mult = Button(root,text = '*',font = ('calibri',20,'bold'),bg='yellow',width = 3,command = Mult)
mult.place(x=190,y=100)

div = Button(root,text = '/',font = ('calibri',20,'bold'),bg = 'yellow',width =3,command = Div)
div.place(x=280,y = 100)

total_label = Label(root,text = "Result: ",font=('calibri',20,'bold'))
total_label.place(x=50,y=180)



root.mainloop()