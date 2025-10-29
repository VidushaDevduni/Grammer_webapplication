import tkinter as tk
from tkinter import ttk
from tkinter import*
from textblob import TextBlob
from googletrans import Translator, LANGUAGES


win = tk.Tk()
win.geometry("800x600")
win.config(background="RosyBrown1")
win.resizable(False,False)

def check():
    word = entry1.get()
    blob = TextBlob(word)
    spell = str(blob.correct())


    if word == spell:
        lbl1.config(text='Spellings are corrected')
    else:
        lbl1.config(text=f"{spell}")

    return spell



def translate():
    corectText = lbl1.cget("text")
    if corectText != 'Spellings are correct':
        word = corectText
    else:
        word = entry1.get()

    target_language_code = [code for code, name in LANGUAGES.items() if name == com.get()][0]
    translator = Translator()
    translation = translator.translate(word, dest=target_language_code)
    lbl2.config(text=translation.text)

   

        



lblfram1 = LabelFrame(win, text="Spelling Checker and Translate",width=755,height=555,fg="black",font=30 ,bg="old lace")
                    
lblfram1.grid(row=0,column=0,padx=20,pady=20)

entry1 = Entry(lblfram1,bg="RosyBrown1",fg="black",font=1,width=30,)
entry1.place(x=60,y=100)
btn = Button(lblfram1,font=5,text="Enter",bg="pink3",width=20,activebackground="pink3",command=check)
btn.place(x=500,y=100)

lbl1 = Label(lblfram1,width=60,height=1,background="pink",fg="black",font=10)
lbl1.place(x=60,y=180)

languages = list(LANGUAGES.values())
com = ttk.Combobox(lblfram1, values=languages, font=5, state="readonly")
com.place(x=60, y=280)
com.set("English")


transButton = tk.Button(lblfram1, text="Translate", bg="pink3", width=20, activebackground="pink3", command=translate,font=5)
transButton.place(x=500, y=280)

lbl2 = Label(lblfram1, width=60, height=1, background="pink", fg="black", font=10)
lbl2.place(x=60, y=350)

win.mainloop()