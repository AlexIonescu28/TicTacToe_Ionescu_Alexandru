import tkinter as tk
import random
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
            return Board[i][0]

    for j in range(3):
        ok = True
        for i in range(2):
            if (Board[i][j] != Board[i+1][j] or Board[i][j] == ' '):
                ok = False 
        if(ok == True):
            return Board[0][j]

    if(Board[0][0] != ' ' and Board[0][0] == Board[1][1] and Board[1][1] == Board[2][2]):
        return Board[0][0]

    if(Board[0][2] != ' ' and Board[0][2] == Board[1][1] and Board[1][1] == Board[2][0]):
        return Board[0][2]
          
    return None

def turn (playerOneTurn):
    if(playerOneTurn == True):
        return 'Player1'
    else:
        return 'Player2'

def resetGame():
    global Board, playerOneTurn, gameOver, numberOfMoves, aiMoveCount
    Board = [[' ', ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
    playerOneTurn = True
    gameOver = False
    numberOfMoves = 0
    aiMoveCount = 0
    canvas.delete('piece')  
    turnLabel.config(text='Player 1 turn!')
   
def backToMainMenu():
    global scoreX, scoreO, scoreDraws
    scoreX = 0
    scoreO = 0
    scoreDraws = 0
    scoreLabel.config(text=f'X: {scoreX}  |  0: {scoreO}  |  Draws: {scoreDraws}')
    gameFrame.pack_forget()
    menuFrame.pack(expand=True)

def startGame(mode):
    global gameMode
    gameMode = mode
    menuFrame.pack_forget()
    gameFrame.pack()
    resetGame()

def randomMove(Board):
    empty_cells = []
    for i in range(3):
        for j in range(3):
            if(Board[i][j] == ' '):
                empty_cells.append((i, j))
    return random.choice(empty_cells)

def isBoardFull(minimaxBoard):
    for i in range(3):
        for j in range(3):
            if(minimaxBoard[i][j] == ' '):
                return False
    return True

def minimaxMove(minimaxBoard, depth, isMaximizing):
    if(checkWin(minimaxBoard) == '0'):
        return 1000 - depth

    if(checkWin(minimaxBoard) == 'x'):
        return -1000 + depth

    if(isBoardFull(minimaxBoard)):
        return 0

    if(isMaximizing):
        bestScore = -1000
        for i in range(3):
           for j in range(3):
               if(minimaxBoard[i][j] == ' '):
                   minimaxBoard[i][j] = '0'
                   score = minimaxMove(minimaxBoard, depth+1, False)
                   minimaxBoard[i][j] = ' '
                   bestScore = max(bestScore,score)

        return bestScore

    else:
         bestScore = 1000
         for i in range(3):
            for j in range(3):
              if(minimaxBoard[i][j] == ' '):
                 minimaxBoard[i][j] = 'x'
                 score = minimaxMove(minimaxBoard, depth+1, True)
                 minimaxBoard[i][j] = ' '
                 bestScore = min(bestScore,score)

         return bestScore

def optimalMove():
    bestScore = -10000
    row = -1
    col = -1
    for i in range(3):
      for j in range(3):
          if(Board[i][j] == ' '):
             Board[i][j] = '0'
             score = minimaxMove(Board, 0, False)
             Board[i][j] = ' '
             if(score > bestScore):
                 bestScore = score
                 row = i
                 col = j
             

    if(row != -1 and col != -1):
        return row,col
    else:
        return None

def handleAiMove(gameMode,aiMoveCount):

    if(gameMode == 'PvE_Easy'):
        row, col = randomMove(Board)

    if(gameMode == 'PvE_Hard'):
        row, col = optimalMove()

    if(gameMode == 'PvE_Medium'):
        if(aiMoveCount % 2 == 1):
            
            row, col = optimalMove()
            
        else:
            row, col = randomMove(Board)
            

    return row,col

def onCanvasClick(event):

    global playerOneTurn, numberOfMoves, gameOver, aiMoveCount, scoreX, scoreO, scoreDraws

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

        if(checkWin(Board) != None):
            gameOver = True
            if(checkWin(Board) == 'x'):
                winner = 'Player 1'
                scoreX = scoreX + 1
            else:
                winner = 'Player 2'
                scoreO = scoreO + 1

            scoreLabel.config(text=f'X: {scoreX}  |  0: {scoreO}  |  Draws: {scoreDraws}')
            if messagebox.askyesno('Final', f'{winner} wins!\nPlay again?'):
               resetGame()
            else:
                 resetGame()
                 backToMainMenu()
        else:
            if(numberOfMoves == 9):
                gameOver = True
                scoreDraws = scoreDraws + 1
                scoreLabel.config(text=f'X: {scoreX}  |  0: {scoreO}  |  Draws: {scoreDraws}')
                if messagebox.askyesno('Final', 'Draw!\nPlay again?'):
                     resetGame()
                else:
                    resetGame()
                    backToMainMenu()
            else:
                if(gameMode == 'PvP'):
                    playerOneTurn = not playerOneTurn
                    player = turn(playerOneTurn)
                    turnLabel.config(text=f'{player} turn!')
                else:
                    aiMoveCount = aiMoveCount + 1
                    aiRow, aiCol = handleAiMove(gameMode, aiMoveCount)
                    aiCenter_x = aiCol * cellSize + cellSize // 2
                    aiCenter_y = aiRow * cellSize + cellSize // 2

                    Board[aiRow][aiCol] = '0'
                    canvas.create_text(aiCenter_x, aiCenter_y, text='0', font=('Arial', 40, 'bold'), tags='piece')
                    numberOfMoves = numberOfMoves + 1
                    if(checkWin(Board) != None):
                        gameOver = True
                        scoreO = scoreO + 1
                        scoreLabel.config(text=f'X: {scoreX}  |  0: {scoreO}  |  Draws: {scoreDraws}')
                        canvas.update()
                        if messagebox.askyesno('Final', 'AI wins!\nPlay again?'):
                            resetGame()
                        else:
                            resetGame()
                            backToMainMenu()
                    else:
                        turnLabel.config(text='Player 1 turn!')


            
        
Board = [[' ',' ',' '],[' ',' ',' '],[' ',' ',' ']]
playerOneTurn = True
gameOver = False
numberOfMoves = 0   
scoreX = 0
scoreO = 0
scoreDraws = 0
gameMode = 'PvP'
aiMoveCount = 0

root = tk.Tk()

root.geometry('800x550')

root.title('TicTacToe')

menuFrame = tk.Frame(root)
menuFrame.pack(expand=True)

titleLabel = tk.Label(menuFrame, text='Tic-Tac-Toe', font=('Arial', 28, 'bold'))
titleLabel.pack(pady=40)

pvpButton = tk.Button(menuFrame, text='PvP', font=('Arial', 14), width=18, command=lambda: startGame('PvP'))
pvpButton.pack(pady=8)

pveEasyButton = tk.Button(menuFrame, text='PvE (Easy)', font=('Arial', 14), width=18, command=lambda: startGame('PvE_Easy'))
pveEasyButton.pack(pady=8)

pveMediumButton = tk.Button(menuFrame, text='PvE (Medium)', font=('Arial', 14), width=18, command=lambda: startGame('PvE_Medium'))
pveMediumButton.pack(pady=8)

pveHardButton = tk.Button(menuFrame, text='PvE (Hard)', font=('Arial', 14), width=18, command=lambda: startGame('PvE_Hard'))
pveHardButton.pack(pady=8)



gameFrame = tk.Frame(root)

cellSize = 150

canvas = tk.Canvas(gameFrame, width=cellSize*3, height=cellSize*3, bg='white')
canvas.pack()



turnLabel =tk.Label(gameFrame, text='Player 1 turn!', font=('Arial', 16, 'bold'))
turnLabel.pack(pady=10)

scoreLabel = tk.Label(gameFrame, text=f'X: {scoreX}  |  0: {scoreO}  |  Draws: {scoreDraws}', font=('Arial', 14))
scoreLabel.pack(pady=5)



for i in range(1, 3):
    canvas.create_line(0, i * cellSize, cellSize * 3, i * cellSize, width=3)
    canvas.create_line(i * cellSize, 0, i * cellSize, cellSize * 3, width=3)


canvas.bind('<Button-1>', onCanvasClick)

root.mainloop()

