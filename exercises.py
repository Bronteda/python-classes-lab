class Game:
    def __init__(self, turn='X', tie=False, winner=None):
        self.turn = turn
        self.tie = tie
        self.winner = winner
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

    def print_message(self):
        if (self.tie and self.winner == None):
            print("Tie Game")
        elif (not self.winner == None and not self.tie):
            print(f"{self.winner} wins this round")
            return
        else:
            print(f"It's player {self.turn}'s turn")

    def check_winner(self):
        winning_combo = [['a1', 'b1', 'c1'], ['a2', 'b2', 'c2'],
                         ['a3', 'b3', 'c3'], ['a1', 'a2', 'a3'],
                         ['b1', 'b2', 'b3'], ['c1', 'c2', 'c3'],
                         ['a1', 'b2', 'c3'], ['c1', 'b2', 'a3']
                         ]
        for line in winning_combo:
            a, b, c = line
            # print(f"a:{a} b:{b} c:{c}")
            if (self.turn == self.board[a] and self.turn == self.board[b] and self.turn == self.board[c]):
                self.winner = self.turn
                return self.print_message()

    def get_move(self):
        if (self.winner is not None or self.tie):
            return

        move = input(f"Enter a valid move (example: A1): ").lower()
        if move not in self.board or self.board[move] is not None:
            print("Wasn't a valid input")
            return self.get_move()
        else:
            # change the board
            self.board[move] = self.turn
            # check for winner before switching turn and rerendering the board
            if (self.turn == 'X'):
                self.turn = "O"
            else:
                self.turn = 'X'


    def check_tie(self):
        for i in self.board:
            if self.board[i] is None:
                return  # Found an empty space, not a tie
        if self.winner is None:
            self.tie = True

    def render(self):
        #this will only show board and message
        self.print_board()
        self.print_message()

    def play_game(self):
        print("Welcome To Tic-Tac-Toe")
        #game is being controlled here 
        while self.winner is None and not self.tie:
            self.print_board()
            self.print_message()
            self.get_move()
            self.check_tie()
            self.check_winner()
        self.print_board()
        self.print_message()


game_instance = Game()
game_instance.play_game()
