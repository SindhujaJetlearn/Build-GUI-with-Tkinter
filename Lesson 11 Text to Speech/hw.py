from tkinter import *
from gtts import gTTS
import os
import time

def speak():
    text = entry1.get()
    lang = lang_var.get()
    if text:
        tts = gTTS(text = text, lang = lang)
        filename = f"pronounce_{int(time.time())}.mp3"
        tts.save(filename)
        os.system(f'start {filename}')

languages = {
    "en" : "english",
    "es" : "spanish",
    "fr" : "french",
    "de" : "german",
    "hi" : "hindi",
    "ja" : "japanese"
}

root = Tk()
root.title("Pronounciation helper")
root.geometry("350x185")

frame1 = Frame(root, bg = "lightPink", height = 100)
frame1.pack(fill=X)

frame2 = Frame(root, bg = "lightBlue", height=200)
frame2.pack(fill=X)

label1 = Label(frame1, text="Enter your text: ", bg="lightPink")
label1.pack(pady=10)

entry1 = Entry(frame2, width=40)
entry1.pack(pady=10)

label2 = Label(frame2, text="Select your language:", bg = "lightBlue")
label2.pack()

lang_var = StringVar(value="en")
lang_menu = OptionMenu(frame2, lang_var, *languages.keys())
lang_menu.pack(pady=5)

button1 = Button(frame2, text="Listen", command=speak)
button1.pack(pady= 10)



root.mainloop()