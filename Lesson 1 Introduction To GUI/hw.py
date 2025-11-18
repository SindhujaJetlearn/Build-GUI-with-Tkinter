
from tkinter import *
from tkinter.ttk import *
import time

root = Tk()
root.geometry("300x200")
root.title("Library")


email_label = Label(root,text="Email")
email_label.place(x=30,y=10)

email_entry = Entry(root,width=30)
email_entry.place(x=70,y=10)

password_label=Label(root,text="Password")
password_label.place(x=10,y=50)

password_entry = Entry(root,width=30)
password_entry.place(x=70,y=50)


progressbar = Progressbar(root, orient = HORIZONTAL, length = 100,mode = "determinate")
progressbar.place(x=100,y=140)

def OpenWin():
    root.destroy()

    wn = Tk()
    wn.geometry("200x200")
    wn.title("Book shelf")

    label_books = Label(wn,text="List of books:")
    label_books.pack(pady=20)

    scrollbar = Scrollbar(wn)
    scrollbar.pack(side=RIGHT,fill=Y)

    listbox = Listbox(wn,yscrollcommand=scrollbar.set)
    listbox.pack()

    for i in range(1,21):
        listbox.insert(END,"Book " + str(i))

    scrollbar.config(command=listbox.yview)

def Bar():
    progressbar['value'] = 20
    root.update_idletasks()
    time.sleep(1)

    progressbar['value'] = 40
    root.update_idletasks()
    time.sleep(1)

    progressbar['value'] = 60
    root.update_idletasks()
    time.sleep(1)

    progressbar['value'] = 80
    root.update_idletasks()
    time.sleep(1)

    progressbar['value'] = 100
    root.update_idletasks()
    time.sleep(1)

    if progressbar['value'] == 100:
        OpenWin()




submit = Button(root, text = 'Submit', command = Bar)
submit.place(x=120,y=100)






root.mainloop()