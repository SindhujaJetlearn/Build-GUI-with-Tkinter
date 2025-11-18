import tkinter as tk
from tkcalendar import Calendar
#pip install tkcalendarpip install tkcalendar

root = tk.Tk()
root.title("Calendar")

cal = Calendar(root, selectmode="day")
cal.pack(pady=20)

def show_date():
    tk.Label(root, text=f"Selected date: {cal.get_date()}").pack()

tk.Button(root, text="Get Date", command=show_date).pack()
root.mainloop()