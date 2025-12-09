from tkinter import *
import random

root = Tk()
root.geometry('600x300')
root.config(background='white')
root.title("Rock, Paper, Scissors")

playerscore = 0
computerscore = 0

options = [('rock', 0), ('paper', 1), ('scissors', 2)]

def computerwins():
    global playerscore,computerscore
    computerscore = computerscore + 1
    winlabel.config(text= 'Computer Wins!')
    computerscorelabel.config(text = 'Computer Score: '+ str(computerscore))
    playerscorelabel.config(text = 'Player Score: '+str(playerscore))

def playerwins():
    global playerscore, computerscore
    playerscore = playerscore + 1
    winlabel.config(text = 'Player Wins!')
    computerscorelabel.config(text = 'Computer Score:'+str(computerscore))
    playerscorelabel.config(text = 'Player Score: '+ str(playerscore))

def tie():
    global playerscore, computerscore
    winlabel.config(text = 'Tie!')
    computerscorelabel.config(text = 'Computer Score:'  + str(computerscore))
    playerscorelabel.config(text = 'Player Score: '+str(playerscore))

def computer_choice():
    return random.choice(options)

def player_choice(playerinput):
    global playerscore, computerscore
    computerinput = computer_choice()
    playerselectedlabel.config(text= 'You Selected: ' +playerinput[0])
    computerselectedlabel.config(text= 'Computer Selected: '+ computerinput[0])

    if computerinput == playerinput:
        tie()
    
    if playerinput[1] == 0:
        if computerinput[1] == 1:
            computerwins()
        elif computerinput[1] == 2:
            playerwins()
    
    if playerinput[1] == 1:
        if computerinput[1] == 0:
            playerwins()
        elif computerinput[1] == 2:
            computerwins()
    
    if playerinput[1] == 2:
        if computerinput[1] == 0:
            computerwins()
        if computerinput[1] == 2:
            playerwins()



titlelabel = Label(root, text= 'Rock Paper Scissors', fg = 'grey', bg = 'white', bd = 20)
titlelabel.pack(side='top')

winlabel = Label(root, text= "Let's start the game", fg = 'green', bg = 'white', bd = 15)
winlabel.pack(side='top')

frame = Frame(root, background= 'white')
frame.pack()

player_options = Label(frame, text= 'Your Options: ', fg = "grey", bg = 'white')
player_options.grid(row = 0, column=0, pady=8)

scorelabel = Label(frame, text = 'Score: ', fg = 'grey', bg = 'white')
scorelabel.grid(row= 3, column = 0, pady = 8)

rockbutton  = Button(frame, text = 'Rock', fg = 'black', bg= 'red', command = lambda: player_choice(options[0]))
rockbutton.grid(row = 2, column = 1)

paperbutton = Button(frame, text = 'Paper', fg = 'black', bg = 'grey', command = lambda: player_choice(options[1]))
paperbutton.grid(row = 2, column = 2)

Scissorsbutton = Button(frame, text = 'Scissors', fg= 'black', bg = 'light blue', command = lambda: player_choice(options[2]))
Scissorsbutton.grid(row = 2, column= 3)

playerselectedlabel = Label(frame, text = 'You selected: ', fg = 'black', bg = 'white')
playerselectedlabel.grid(row = 4, column= 1)

playerscorelabel = Label(frame, text = 'Player score: ', fg = 'black', bg = 'white')
playerscorelabel.grid(row = 4, column = 2)

computerselectedlabel = Label(frame, text = 'Computer selected: ', fg = 'black', bg = 'white')
computerselectedlabel.grid(row = 5, column = 1)

computerscorelabel = Label(frame, text = 'Computer score', fg = 'black', bg = 'white')
computerscorelabel.grid(row = 5, column = 2)














root.mainloop()