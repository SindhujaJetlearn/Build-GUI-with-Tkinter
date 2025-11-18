from tkinter import *
from tkinter.ttk import *
import tkinter.font as font 
from tkinter.filedialog import asksaveasfile

twix = Tk()
twix.geometry("1500x950")
twix.title("Country Review App")

# India
india_label = Label(twix, text="India 🇮🇳", font=("arial", 50, "bold"))
india_label.place(x=50,y=70)

def annyeong():
    files=[("All Files","*.*"),("Python Files","*.py"),("Text Document","*.txt")]
    file=asksaveasfile(filetypes=files,defaultextension=files)

def next():
    newGUI=Tk()
    newGUI.geometry("800x400")
    newGUI.title("Country Review App (Review Window)")
    country_entry=Entry(newGUI,width=70)
    country_entry.place(x=75,y=150)
    country_button=Button(newGUI,text="Submit Review",command=newGUI.destroy)
    country_button.place(x=600,y=230)
    save_button=Button(newGUI,text="Save Review",command=annyeong)
    save_button.place(x=600,y=280)
    newGUI.mainloop()


indian_label = Label(twix, text="India is a vibrant mix of history, culture, and incredible food, with sights like the Taj Mahal and the busy", font=("arial", 15, "bold"))
indian_label.place(x=550, y=80)

bharat = Label(twix, text="streets of Mumbai. The crowds can be overwhelming, but the warmth of the people makes up for it.", font=("arial", 15, "bold"))
bharat.place(x=550, y=110)

ratebharat = Label(twix, text="Rating: 9.8/10 (Highly recommended to visit)", font=("arial", 15, "bold"))
ratebharat.place(x=550, y=140)

india_button = Button(twix, text="Place Your Own Review",command=next)
india_button.place(x=550, y=170)

# South Korea
southk_label = Label(twix, text="South Korea 🇰🇷", font=("arial", 50, "bold"))
southk_label.place(x=50, y=220)

korea = Label(twix, text="South Korea blends futuristic cities with rich traditions, from Seoul’s neon streets to ancient palaces.", font=("arial", 15, "bold"))
korea.place(x=550, y=230)

korean_label = Label(twix, text="The food is amazing, and the efficiency is impressive, though language barriers can be tricky.", font=("arial", 15, "bold"))
korean_label.place(x=550, y=260)

squid = Label(twix, text="Rating: 9.5/10 (Highly recommended to visit)", font=("arial", 15, "bold"))
squid.place(x=550, y=290)

korea_button = Button(twix, text="Place Your Own Review",command=next)
korea_button.place(x=550, y=320)

# The Netherlands
nl_label = Label(twix, text="The Netherlands 🇳🇱", font=("arial", 50, "bold"))
nl_label.place(x=50, y=370)

dutch_label = Label(twix, text="Beautiful canals, windmills, and bikes everywhere. The laid-back atmosphere is great, but the weather is unpredictable.", font=("arial", 15, "bold"))
dutch_label.place(x=550, y=380)

rate_nl = Label(twix, text="Rating: 9.0/10 (Great place to live and visit)", font=("arial", 15, "bold"))
rate_nl.place(x=550, y=410)

nl_button = Button(twix, text="Place Your Own Review",command=next)
nl_button.place(x=550, y=440)

# Switzerland
swissland_label = Label(twix, text="Switzerland 🇨🇭", font=("arial", 50, "bold"))
swissland_label.place(x=50, y=520)

swiss_label = Label(twix, text="Breathtaking landscapes, high quality of life, and amazing chocolate! However, everything is really expensive.", font=("arial", 15, "bold"))
swiss_label.place(x=550, y=530)

rate_swiss = Label(twix, text="Rating: 9.2/10 (Must visit for nature lovers)", font=("arial", 15, "bold"))
rate_swiss.place(x=550, y=560)

swiss_button = Button(twix, text="Place Your Own Review",command=next)
swiss_button.place(x=550, y=590)

# Namibia
namibia_label = Label(twix, text="Namibia 🇳🇦", font=("arial", 50, "bold"))
namibia_label.place(x=50, y=670)

nami_label1 = Label(twix, text="Namibia is a country of vast, stunning landscapes, home to the Namib Desert, one of the oldest in the world.", font=("arial", 15, "bold"))
nami_label1.place(x=550, y=680)

nami_label2 = Label(twix, text="The famous Sossusvlei dunes attract visitors with their massive red sand formations.", font=("arial", 15, "bold"))
nami_label2.place(x=550, y=710)

nami_label3 = Label(twix, text="Etosha National Park offers incredible safaris, with lions, elephants, and rhinos roaming freely.", font=("arial", 15, "bold"))
nami_label3.place(x=550, y=740)

nami_label4 = Label(twix, text="Traveling can be challenging due to vast distances, but the breathtaking scenery makes it worthwhile.", font=("arial", 15, "bold"))
nami_label4.place(x=550, y=770)

rate_nami = Label(twix, text="Rating: 8.8/10 (Best for adventure seekers)", font=("arial", 15, "bold"))
rate_nami.place(x=550, y=800)

namibia_button = Button(twix, text="Place Your Own Review",command=next)
namibia_button.place(x=550, y=830)

twix.mainloop()