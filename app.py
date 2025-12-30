import tkinter as tk

laki = tk.Tk()
laki.geometry("400x630")
laki.title("hello !")

text = tk.Text(laki, font = ("arial", 20), width = 21, height = 3)    #adding a text
text.pack(pady = 25)

text.insert(1.0, '''            سلام!
اين اولين کد با لپ تاپ جديدمه !''')

#adding a button
def btn():
    
    text.delete(1.0, "end")
    text.insert(1.0, '''
         ديدي چي شد ؟''')

button = tk.Button(laki, font = ("arial", 20), text = "بزن روم يه اتفاقي مي افته", width = 15, height = 3, command = btn)
button.pack(pady = 40)

def btn2():
    
    txt = tk.Text(laki, font = ("arial", 20), width = 20, height = 1)
    txt.pack(pady = 25)
    
    txt.insert(1.0, "عوضي مگه نميگم نزن")

button2 = tk.Button(laki, font = ("arial", 20), width = 15, height = 3, text = "بزني خري", command = btn2)
button2.pack(pady = 20)



laki.mainloop()