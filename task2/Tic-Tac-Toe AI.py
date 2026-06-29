import math


class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]
        self.human = 'X'
        self.ai = 'O'

    def display_board(self):
        print("\n")
        for i in range(3):
            print(" " + self.board[i * 3] + " | " +
                  self.board[i * 3 + 1] + " | " +
                  self.board[i * 3 + 2])
            if i < 2:
                print("---+---+---")
        print()

    def display_positions(self):
        print("\nBoard Positions\n")
        print(" 1 | 2 | 3")
        print("---+---+---")
        print(" 4 | 5 | 6")
        print("---+---+---")
        print(" 7 | 8 | 9\n")

    def available_moves(self):
        return [i for i in range(9) if self.board[i] == ' ']

    def make_move(self, position, player):
        if self.board[position] == ' ':
            self.board[position] = player
            return True
        return False

    def winner(self, player):
        wins = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]

        for combo in wins:
            if all(self.board[pos] == player for pos in combo):
                return True
        return False

    def board_full(self):
        return ' ' not in self.board

    def minimax(self, is_maximizing):

        if self.winner(self.ai):
            return 1

        if self.winner(self.human):
            return -1

        if self.board_full():
            return 0

        if is_maximizing:

            best_score = -math.inf

            for move in self.available_moves():

                self.board[move] = self.ai
                score = self.minimax(False)
                self.board[move] = ' '

                best_score = max(best_score, score)

            return best_score

        else:

            best_score = math.inf

            for move in self.available_moves():

                self.board[move] = self.human
                score = self.minimax(True)
                self.board[move] = ' '

                best_score = min(best_score, score)

            return best_score

    def best_move(self):

        best_score = -math.inf
        move = None

        for i in self.available_moves():

            self.board[i] = self.ai
            score = self.minimax(False)
            self.board[i] = ' '

            if score > best_score:
                best_score = score
                move = i

        return move

    def play(self):

        print("=" * 45)
        print("        TIC-TAC-TOE AI")
        print("=" * 45)

        self.display_positions()

        while True:

            self.display_board()

            while True:

                try:
                    user = int(input("Enter position (1-9): ")) - 1

                    if user not in range(9):
                        print("Choose a number between 1 and 9.")
                        continue

                    if self.make_move(user, self.human):
                        break

                    print("Position already occupied.")

                except ValueError:
                    print("Please enter a valid number.")

            if self.winner(self.human):
                self.display_board()
                print("Congratulations! You Win!")
                break

            if self.board_full():
                self.display_board()
                print("Match Draw!")
                break

            print("AI is thinking...")

            ai_move = self.best_move()
            self.make_move(ai_move, self.ai)

            if self.winner(self.ai):
                self.display_board()
                print("AI Wins!")
                break

            if self.board_full():
                self.display_board()
                print("Match Draw!")
                break


if __name__ == "__main__":
    game = TicTacToe()
    game.play()