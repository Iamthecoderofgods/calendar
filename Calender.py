from tkinter import *

root = Tk()
root.geometry("1000x1000")
Lb = Label(root,activebackground="yellow")
def load_calendar():
    pass
btn = Button(root, text="show calender",bd = 5,background="black",command=load_calendar,foreground="white")

calendar = Label(root,text="Calendar")

btn.pack()
calendar.pack()
Lb.pack()

root.mainloop()
