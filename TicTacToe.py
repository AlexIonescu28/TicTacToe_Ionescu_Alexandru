def printBoard(Board):
    for i in range(3):
          for j in range(3):
              print(Board[i][j], end=" ")
          print()  
       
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

    



Board = [[' ',' ',' '],[' ',' ',' '],[' ',' ',' ']]

Board1 = [['0','0','0'],['0','0','0'],['0','0','0']]

playerOneTurn = True
gameOver = False
numberOfMoves = 0



while gameOver == False :

     if(playerOneTurn):
       print('Player 1 turn!')
     else:
         print('Player 2 turn!')


     print('Enter row:')

     row = input()

     print('Enter column:')

     column = input()

     if(checkMove(Board,row,column) == True):
         if(playerOneTurn == True):
          Board[int(row)][int(column)]='x'
         else:
             Board[int(row)][int(column)]='0' 
             
         print()
         printBoard(Board)
         playerOneTurn = not playerOneTurn
         numberOfMoves = numberOfMoves + 1
         print(checkWin(Board))
         
     else:
         print('Invalid move! Pick a raw and a column between 0 and 2!')

     if(checkWin(Board) == True):
         gameOver = True
         if(playerOneTurn == False):
             print('Player 1 wins!')
         else:
             print('Player 2 wins!')
            

     if(checkWin(Board) == False and numberOfMoves == 9):
          gameOver = True
          print('Draw')





     