__author__ = "Dipanjan Banik"

import os
from tkinter import *
from tkinter import messagebox
import about
import about2
import matplotlib.pyplot as mpl
import matplotlib.patches as mplp
#from admin import about as ad
#import admin as ad

main = Tk()
main.geometry("1366x768")
main.title("Bill the Deal")
main.iconbitmap(f"C:/Users/Dipanjan/Desktop/Bill the Deal/Bill the Deal/images/icon.ico")  # Set icon (replace "icon.ico" with your icon file)
main.resizable(0,0)


def aexit():
    sure = messagebox.askyesno("Exit", "Are you sure you want to exit?", parent=main)
    if sure == True:
        main.destroy()


main.protocol("WM_DELETE_WINDOW", aexit)


def call():
    main.withdraw()
    os.system("python oo.py")
    main.deiconify()


# def about1(bg_color='pink'):
#     img5 = mpl.imread("./images/about.png")
#
#     fig, ax = mpl.subplots()
#     rect = mplp.Rectangle((0, 0), 1, 1, linewidth=1, edgecolor='none', facecolor=bg_color)
#     ax.add_patch(rect)
#     ax.imshow(img5)
#     ax.axis('off')
#
#     #mpl.imshow(img)
#     #mpl.axis('off')
#     mpl.show()
#     pass



label1 = Label(main)
label1.place(relx=0, rely=0, width=1366, height=768)
img = PhotoImage(file="./images/b1.png")
label1.configure(image=img)

button1 = Button(main)
button1.place(relx=0.316, rely=0.446, width=146, height=90)
button1.configure(relief="flat")
button1.configure(overrelief="flat")
button1.configure(activebackground="#ffffff")
button1.configure(cursor="hand2")
button1.configure(foreground="#ffffff")
button1.configure(background="#ffffff")
button1.configure(borderwidth="0")
img2 = PhotoImage(file="./images/start.png")
button1.configure(image=img2)
button1.configure(command=call)

button2 = Button(main)
button2.place(relx=0.566, rely=0.448, width=146, height=90)
button2.configure(relief="flat")
button2.configure(overrelief="flat")
button2.configure(activebackground="#ffffff")
button2.configure(cursor="hand2")
button2.configure(foreground="#ffffff")
button2.configure(background="#ffffff")
button2.configure(borderwidth="0")
img3 = PhotoImage(file="./images/exit.png")
button2.configure(image=img3)
button2.configure(command=aexit)

button3 = Button(main)
button3.place(relx=0.08, rely=0.855, width=85, height=17)
button3.configure(relief="flat")
button3.configure(overrelief="flat")
button3.configure(activebackground="#ffffff")
button3.configure(cursor="hand2")
button3.configure(foreground="#ffffff")
button3.configure(background="#ffffff")
button3.configure(borderwidth="0")
img4 = PhotoImage(file="./images/aboutus.png")
button3.configure(image=img4)
button3.configure(command=about2.about)

main.mainloop()
