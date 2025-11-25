from tkinter import *
import calendar

root = Tk()
root.geometry("1000x1000")
root.title("Calendar App")

Calendar = Label(root, text="Calendar", font=("Arial", 24, "bold"),
                 foreground="blue", background="lightgray",
                 padx=20, pady=20)

Lb = Label(root, text="Enter Year:")
Year = Entry(root, width=20, bg="white")

def load_calendar():
    # Create second window (this is okay!)
    new_window = Tk()
    new_window.geometry("1000x1000")
    new_window.title("Calendar Output")

    # Fetch the year
    year = int(Year.get())

    # Generate calendar text
    cal_text = calendar.calendar(year)

    # Create text box and insert the calendar
    Cal_text = Text(new_window, font=("Courier", 10))
    Cal_text.insert(INSERT, cal_text)
    Cal_text.pack(expand=True, fill="both")

btn = Button(root, text="Show Calendar", bd=5, background="black",command=load_calendar, foreground="white", font=("Arial", 12))

Exit = Button(root, text="Exit", bd=5, background="red",command=root.destroy, foreground="white", font=("Arial", 12))

Calendar.pack(pady=20)
btn.pack(pady=10)
Lb.pack(pady=10)
Year.pack()
Exit.pack(pady=10)

root.mainloop()

