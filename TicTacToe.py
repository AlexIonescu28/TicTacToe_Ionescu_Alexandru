import tkinter as tk
from tkinter import messagebox

def checkMove(Board,row,column):
    validInputs=['0','1','2']  
    if(row not in validInputs):
        return False
    if(column not in validInputs):
        return False
    if(Board[int(row)][int(column)]!=' '):
            return False
    return True       

def checkWin(Board):
 for i in range(3):
     ok = True
     for j in range(2):
       if (Board[i][j] != Board[i][j+1] or Board[i][j] == ' '):
             ok = False

     if(ok == True):
         return True

 for j in range(3):
     ok = True
     for i in range(2):
        if (Board[i][j] != Board[i+1][j] or Board[i][j] == ' '):
            ok = False 

     if(ok == True):
         return True

 if(Board[0][0] != ' ' and Board[0][0] == Board[1][1] and Board[1][1] == Board[2][2]):
     return True

 if(Board[0][2] != ' ' and Board[0][2] == Board[1][1] and Board[1][1] == Board[2][0]):
     return True
          
 return False

def turn (playerOneTurn):
    if(playerOneTurn == True):
        return 'Player1'
    else:
        return 'Player2'

def reset_game():
    global Board, playerOneTurn, gameOver, numberOfMoves
    Board = [[' ', ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
    playerOneTurn = True
    gameOver = False
    numberOfMoves = 0
    canvas.delete('piece')  
    turnLabel.config(text='Player 1 turn!')

def start_game(mode):
    global gameMode
    gameMode = mode
    menuFrame.pack_forget()
    gameFrame.pack()
    reset_game()


def on_canvas_click(event):

    global playerOneTurn, numberOfMoves, gameOver

    if (gameOver == True):
        return

    row = event.y // cellSize
    col = event.x // cellSize
    
    if(checkMove(Board, str(row), str(col)) == True):
        center_x = col * cellSize + cellSize // 2
        center_y = row * cellSize + cellSize // 2

        if(playerOneTurn ==True):
            Board[row][col] = 'x'
            canvas.create_text(center_x, center_y, text='X', font=('Arial', 40, 'bold'),tags='piece')
        else:
            Board[row][col] = '0'
            canvas.create_text(center_x, center_y, text='0', font=('Arial', 40, 'bold'),tags='piece')

        numberOfMoves = numberOfMoves + 1

        if(checkWin(Board) == True):
            gameOver = True
            if(playerOneTurn == True):
                winner = 'Player 1'
            else:
                winner = 'Player 2'
            if messagebox.askyesno('Final', f'{winner} wins!\nPlay again?'):
               reset_game()
            else:
                root.destroy()
        else:
            if(numberOfMoves == 9):
                gameOver = True
                if messagebox.askyesno('Final', 'Draw!\nPlay again?'):
                     reset_game()
                else:
                    root.destroy()
            else:
                playerOneTurn = not playerOneTurn
                player = turn(playerOneTurn)
                turnLabel.config(text=f'{player} turn!')
            
        
Board = [[' ',' ',' '],[' ',' ',' '],[' ',' ',' ']]
playerOneTurn = True
gameOver = False
numberOfMoves = 0   
gameMode = 'PvP'

root = tk.Tk()

root.geometry('800x550')

root.title('TicTacToe')

menuFrame = tk.Frame(root)
menuFrame.pack(expand=True)

pvpButton = tk.Button(menuFrame, text='PvP', font=('Arial', 14), width=18, command=lambda: start_game('PvP'))
pvpButton.pack(pady=8)

pveEasyButton = tk.Button(menuFrame, text='PvE (Easy)', font=('Arial', 14), width=18, command=lambda: start_game('PvE_Easy'))
pveEasyButton.pack(pady=8)

pveMediumButton = tk.Button(menuFrame, text='PvE (Medium)', font=('Arial', 14), width=18, command=lambda: start_game('PvE_Medium'))
pveMediumButton.pack(pady=8)

pveHardButton = tk.Button(menuFrame, text='PvE (Hard)', font=('Arial', 14), width=18, command=lambda: start_game('PvE_Hard'))
pveHardButton.pack(pady=8)

gameFrame = tk.Frame(root)

cellSize = 150

canvas = tk.Canvas(gameFrame, width=cellSize*3, height=cellSize*3, bg='white')
canvas.pack()


turnLabel =tk.Label(gameFrame, text='Player 1 turn!', font=('Arial', 16, 'bold'))
turnLabel.pack(pady=10)



for i in range(1, 3):
    canvas.create_line(0, i * cellSize, cellSize * 3, i * cellSize, width=3)
    canvas.create_line(i * cellSize, 0, i * cellSize, cellSize * 3, width=3)


canvas.bind('<Button-1>', on_canvas_click)

root.mainloop()

