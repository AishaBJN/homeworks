class Game(): 

    def __init__(self ):
        self.turn = "x"
        self.tie = False 
        self.winner = None
        self.board = {
       'a1': None, 'b1': None, 'c1': None,
       'a2': None, 'b2': None, 'c2': None,
       'a3': None, 'b3': None, 'c3': None,
     } 
        
    
    def print_board(self):
     b = self.board
     print(f"""
        A   B   C
     1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
        ----------
     2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
        ----------
     3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
      """)
     
    def get_move (self):
       player_move = input((f"Enter a valid movie (example: A1): ").lower()) 
       if (player_move in self.board) and  self.board[player_move] == None:
          return player_move
       else:
          print("somthing is wrong, please try again")
          return self.get_move()
       
    def print_message(self):
       if self.tie == True:
           print("Tie game!")

       elif self.winner != None:
           print(f"{self.winner} wins the game!")
           
       else:
         print(f"It's player {self.turn}'s turn!")


      
    def chick_winner(self): 
       if self.board["a1"] == self.board["b1"] == self.board["c1"]:
          return f" {self.turn} you win!"
       elif self.board["a2"] == self.board["b2"] == self.board["c2"]:
             return f" {self.turn} you win!"
       elif self.board["a3"] == self.board["b3"] == self.board["c3"]:
           return f" {self.turn} you win!"
       elif self.board["a1"] == self.board["a2"] == self.board["a3"]:
             return f" {self.turn} you win!"
       elif self.board["b1"] == self.board["b2"] == self.board["b3"]:
           return f" {self.turn} you win!"
       elif self.board["c1"] == self.board["c2"] == self.board["c3"]:
           return f" {self.turn} you win!"
       elif self.board["a1"] == self.board["b2"] == self.board["c3"]:
           return f" {self.turn} you win!"
       elif self.board["c1"] == self.board["b2"] == self.board["a1"]:
           return f" {self.turn} you win!"
       
       else:
           return self.tie == True 
       
    def chick_tie(self):
        for i in self.board:
            if self.board[i] != None and self.tie == True: 
                return "its a tie "

    def switch_turn(self):
        
        if self.turn == "x":
            self.turn == "o"
        else: 
            self.turn =="x"

    def render(self):
        self.print_board()
        self.print_message()

    def play_game(self):
        
        print("welcom to the game")
        while self.winner == None and self.tie == False:
            self.print_board()
            move = self.get_move()
            self.board[move] = self.turn
            self.winner = self.chick_winner()
            if self.winner == None:
                self.chick_tie()
                if self.chick_tie == False:
                     self.switch_turn()
            self.render()
    
    
    
           
if __name__ == "__main__":
    start = Game()
    start.play_game() 


      
        
    






    