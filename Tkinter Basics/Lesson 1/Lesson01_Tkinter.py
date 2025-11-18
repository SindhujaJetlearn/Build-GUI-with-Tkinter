from tkinter import *

#Create Output screen
root=Tk()
#width,Height
root.geometry("250x250")
root.title("First App")


btn= Button(root, text="Click Here", background="pink",foreground="red",bd=5,command=root.destroy)
#place the button on the screen - pack, place,grid
btn.pack(side="bottom",pady=20)

root.mainloop()