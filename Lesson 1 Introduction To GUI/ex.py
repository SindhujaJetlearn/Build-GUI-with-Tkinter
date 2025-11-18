import tkinter as tk
from tkinter import colorchooser

root = tk.Tk()
root.title("Color Picker")

frame = tk.Frame(root, width=200, height=100, bg="white")
frame.pack(pady=20)

def pick_color():
    #given rbg and hexcode. [1] picks hexcode
    color = colorchooser.askcolor()[1]
    if color:
        frame.config(bg=color)

tk.Button(root, text="Pick a Color", command=pick_color).pack()
root.mainloop()