import os
from tkinter import *
from tkinter import messagebox

oo = Tk()
oo.geometry("1366x768")
oo.title("login")
oo.iconbitmap(f"C:/Users/Dipanjan/Desktop/Bill the Deal/Bill the Deal/images/icon.ico")  # Set icon (replace "icon.ico" with your icon file)
oo.resizable(0, 0)


def Exit():
    sure = messagebox.askyesno("Exit", "Are you sure you want to exit?", parent=oo)
    if sure == True:
        oo.destroy()


oo.protocol("WM_DELETE_WINDOW", Exit)


def emp():
    oo.withdraw()
    os.system("python employee.py")
    oo.deiconify()


def adm():
    oo.withdraw()
    os.system("python admin.py")
    oo.deiconify()


label1 = Label(oo)
label1.place(relx=0, rely=0, width=1366, height=768)
img = PhotoImage(file="./images/main.png")
label1.configure(image=img)

button1 = Button(oo)
button1.place(relx=0.316, rely=0.446, width=146, height=90)
button1.configure(relief="flat")
button1.configure(overrelief="flat")
button1.configure(activebackground="#ffffff")
button1.configure(cursor="hand2")
button1.configure(foreground="#ffffff")
button1.configure(background="#ffffff")
button1.configure(borderwidth="0")
img2 = PhotoImage(file="./images/1.png")
button1.configure(image=img2)
button1.configure(command=emp)

button2 = Button(oo)
button2.place(relx=0.566, rely=0.448, width=146, height=90)
button2.configure(relief="flat")
button2.configure(overrelief="flat")
button2.configure(activebackground="#ffffff")
button2.configure(cursor="hand2")
button2.configure(foreground="#ffffff")
button2.configure(background="#ffffff")
button2.configure(borderwidth="0")
img3 = PhotoImage(file="./images/2.png")
button2.configure(image=img3)
button2.configure(command=adm)

oo.mainloop()
