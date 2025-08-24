class Game ():
    # def __init__(self,turn='X',tie=False,winner=None,board):
    def __init__(self):
        self.turn="X"
        self.tie=False
        self.winner=None
        self.board={
  'a1': None, 'b1': None, 'c1': None,
  'a2': None, 'b2': None, 'c2': None,
  'a3': None, 'b3': None, 'c3': None,
}     
        
    def play_game(self):   
        print("Welcome to the Game !")
        while self.winner is None and not self.tie:
            self.render()
            self.get_move()
            self.check_winner_or_tie()
            self.switch_turn()

        self.render()
        if self.winner:
            print(f"Player {self.winner} wins!")
        else:
            print("It's a tie!")
   

        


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


    def print_message(self):
    ## If there is a tie: print("Tie game!")
        if self.tie:
            print("Tie game!")
    ## If there is a winner: print(f"{self.winner} wins the game!")
        elif self.winner:
            print(f"{self.winner} wins the game!")
    ## Otherwise: print(f"It's player {self.turn}'s turn!")
        else:
            print(f"It's player {self.turn}'s turn!")    

    def render(self):
    # Call upon print_board
        self.print_board()
    ## Call upon print_message
        self.print_message()

    def get_move (self):
        while True:
    # prompt user for input
            move = input(f"Enter a valid movie (example: A1): ").lower()
    # If the input is valid, update the board and break the loop
            if move in self.board:
                if self.board[move] is None:
                    self.board[move] = self.turn
                    break
    # otherwise, print a message notifying the user of the invalid input and allow the loop to continue
                else:
                    print (f'invaled input, choose another place')
        else:
            print('Invalid input, enter a correct key (A1-C3)')

    def check_winner_or_tie(self):
        win_combo = [
        ['a1', 'b1', 'c1'],
        ['a2', 'b2', 'c2'],
        ['a3', 'b3', 'c3'],
        ['a1', 'a2', 'a3'],
        ['b1', 'b2', 'b3'],
        ['c1', 'c2', 'c3'],
        ['a1', 'b2', 'c3'],
        ['c1', 'b2', 'a3']
    ]

        for combo in win_combo:
            a, b, c = combo
            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                self.winner = self.board[a]
                return

        if None not in self.board.values():
            self.tie = True

    def switch_turn(self):
        self.turn = {'X': 'O', 'O': 'X'}[self.turn]
    




game_instance = Game()
game_instance.play_game()
# game_instance.print_board()
# game_instance.print_message()
game_instance.render()

