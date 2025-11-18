from tkinter import *

root=Tk()
root.geometry("780x400")
root.title("ascending or descending?")

def ascend():
    label_error.config(text="") 
    num=[entry1.get(), entry2.get(), entry3.get(), entry4.get(), entry5.get()]
    if all(n.isdigit() for n in num):
        num=[int(n) for n in num]
        for i in range(len(num)):
            for j in range(i, len(num)):
                if num[i]>num[j]:
                    num[i],num[j]=num[j],num[i]
    
        entry1.delete(0,END)
        entry1.insert(0,num[0])
        entry2.delete(0,END)
        entry2.insert(0,num[1])
        entry3.delete(0,END)
        entry3.insert(0,num[2])
        entry4.delete(0,END)
        entry4.insert(0,num[3])
        entry5.delete(0,END)
        entry5.insert(0,num[4])
    else:
        label_error.config(text="Error: Only numbers allowed!", fg="red")

def descend():
    label_error.config(text="")  
    num=[entry1.get(), entry2.get(), entry3.get(), entry4.get(), entry5.get()]
    if all(n.isdigit() for n in num):
        num=[int(n) for n in num]  

        for i in range(len(num)):
            for j in range(i,len(num)):
                if num[i]<num[j]:
                    num[i],num[j]=num[j],num[i]
        
        entry1.delete(0,END)
        entry1.insert(0,num[0])
        entry2.delete(0,END)
        entry2.insert(0,num[1])
        entry3.delete(0,END)
        entry3.insert(0,num[2])
        entry4.delete(0,END)
        entry4.insert(0,num[3])
        entry5.delete(0,END)
        entry5.insert(0,num[4])
    else:
        label_error.config(text="Error: Only numbers allowed!",fg="red")

entry1 = Entry(root, width=10)
entry1.place(x=100,y=100)

entry2 = Entry(root, width=10)
entry2.place(x=220,y=100)

entry3 = Entry(root, width=10)
entry3.place(x=340,y=100)

entry4 = Entry(root, width=10)
entry4.place(x=460,y=100)

entry5 = Entry(root, width=10)
entry5.place(x=580,y=100)

Button(root,text="Ascend",command=ascend,width=10).place(x=260,y=230)
Button(root,text="Descend",command=descend,width=10).place(x=400,y=230)

Label1 = Label(root,text="Do you want to ascend or descend these numbers?",font=("Arial",20,"bold"))
Label1.place(x=30,y=150)

label_error=Label(root,text="",font=("Arial",12,"bold"))
label_error.place(x=30, y=50)

root.mainloop()