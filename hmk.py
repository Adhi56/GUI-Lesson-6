from tkinter import *

root = Tk()
root.geometry('600x300')
root.config(background='white')
root.title("Speed Calculator")

def calculatespeed():
    try:
        distance = float(distanceentry.get())
        time = float(timeentry.get())

        if time <= 0:
            resultlabel.config(text='Time must be greater than 0')
        else:
            speed = distance / time
            resultlabel.config(text='Speed: ' + str(round(speed, 2)) + ' units per hour')
    except:
        resultlabel.config(text='Enter numbers only')

titlelabel = Label(root, text='Speed Calculator', fg='grey', bg='white', bd=20)
titlelabel.pack(side='top')

resultlabel = Label(root, text='Enter distance and time', fg='green', bg='white', bd=15)
resultlabel.pack(side='top')

frame = Frame(root, background='white')
frame.pack()

distancelabel = Label(frame, text='Distance:', fg='black', bg='white')
distancelabel.grid(row=0, column=0, pady=8)

distanceentry = Entry(frame)
distanceentry.grid(row=0, column=1, pady=8)

timelabel = Label(frame, text='Time (hours):', fg='black', bg='white')
timelabel.grid(row=1, column=0, pady=8)

timeentry = Entry(frame)
timeentry.grid(row=1, column=1, pady=8)

calculatebutton = Button(frame, text='Calculate Speed', fg='black', bg='light blue', command=calculatespeed)
calculatebutton.grid(row=2, column=1, pady=10)

root.mainloop()
