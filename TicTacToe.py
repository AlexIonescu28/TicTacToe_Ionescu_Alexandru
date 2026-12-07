def printBoard(Board):
    for i in range(3):
          for j in range(3):
              print(Board[i][j], end=" ")
          print()  
       
def checkMove(row,column):
    validInputs=['0','1','2']  
    if(row not in validInputs):
        return False
    if(column not in validInputs):
        return False
    return True       

#def checkWin():
          




Board = [[' ',' ',' '],[' ',' ',' '],[' ',' ',' ']]

Board1 = [['0','0','0'],['0','0','0'],['0','0','0']]

playerOneTurn = True
gameOver = False



while gameOver == False :

     if(playerOneTurn):
       print("Player 1 turn!")
     else:
         print("Player 2 turn!")


     print("Enter row:")

     row = input()

     print("Enter column:")

     column = input()

     if(checkMove(row,column) == True):
         Board[int(row)][int(column)]='x'
         print()
         printBoard(Board)
         gameOver=True
     else:
         print("Invalid move! Pick a raw and a column between 0 and 2!")

     
     