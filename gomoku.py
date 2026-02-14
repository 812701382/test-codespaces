class Gomoku:
    def __init__(self, board_size=15):
        self.board_size = board_size
        self.board = [[' ' for _ in range(board_size)] for _ in range(board_size)]
        self.current_player = 'X'

    def print_board(self):
        for row in self.board:
            print('|'.join(row))
            print('-' * (self.board_size * 2 - 1))

    def place_move(self, row, col):
        if self.board[row][col] == ' ':
            self.board[row][col] = self.current_player
            return True
        return False

    def check_winner(self, row, col):
        # Check horizontal, vertical, and diagonal directions for a win
        return (self.check_direction(row, col, 1, 0) or  # Horizontal
                self.check_direction(row, col, 0, 1) or  # Vertical
                self.check_direction(row, col, 1, 1) or  # Diagonal (
                self.check_direction(row, col, 1, -1))   # Diagonal (/)

    def check_direction(self, row, col, delta_row, delta_col):
        count = 0
        for d in range(-4, 5):  # Check in both directions
            r, c = row + d * delta_row, col + d * delta_col
            if 0 <= r < self.board_size and 0 <= c < self.board_size and self.board[r][c] == self.current_player:
                count += 1
                if count == 5:
                    return True
            else:
                count = 0
        return False

    def switch_player(self):
        self.current_player = 'O' if self.current_player == 'X' else 'X'

    def ai_move(self):
        import random
        while True:
            row, col = random.randint(0, self.board_size-1), random.randint(0, self.board_size-1)
            if self.place_move(row, col):
                break

    def play(self):
        while True:
            self.print_board()
            if self.current_player == 'X':
                row, col = map(int, input('Enter row and column for X (0-14): ').split())
                if not self.place_move(row, col):
                    print('Invalid move, try again')
                    continue
            else:
                self.ai_move()  # AI makes a move

            if self.check_winner(row, col):
                self.print_board()
                print(f'Player {self.current_player} wins!')
                break

            self.switch_player()

# Run the game
if __name__ == '__main__':
    game = Gomoku()
    game.play()
