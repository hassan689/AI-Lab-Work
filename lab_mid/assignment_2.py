class FencesGame:
    def __init__(self, size, level):
        self.size = size
        self.level = level
        self.board = self.create_board()
        self.playerA = "R"
        self.playerB = "B"
        
    def create_board(self):
        board = []
        for i in range(self.size * 2 - 1):
            row = []
            for j in range(self.size * 2 - 1):
                if i % 2 == 0 and j % 2 == 0:
                    row.append('P')
                elif i % 2 == 0 and j % 2 == 1:
                    row.append('-')
                elif i % 2 == 1 and j % 2 == 0:
                    row.append('|')
                else:
                    row.append(' ')
            board.append(row)
        return board
    
    def get_board(self):
        return self.board
    
    def display_board(self):
        print("\n" + "=" * (self.size * 4))
        for i in range(len(self.board)):
            for j in range(len(self.board[i])):
                print(self.board[i][j], end=" ")
            print()
        print("=" * (self.size * 4))
        print()
    
    def is_valid_move(self, row, col):
        if (0 <= row < len(self.board) and 0 <= col < len(self.board) and
            (self.board[row][col] == '-' or self.board[row][col] == '|') and
            self.board[row][col] not in ['R', 'B']):
            return True
        return False
    
    def make_move(self, board, row, col, player):
        try:
            board[row][col] = player
            return True
        except IndexError:
            return False
    
    def undo_move(self, board, row, col):
        try:
            if board[row][col] in ['R', 'B']:
                if row % 2 == 0:
                    board[row][col] = '-'
                else:
                    board[row][col] = '|'
            return True
        except IndexError:
            return False
    
    def get_available_moves(self, board):
        moves = []
        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] == '-' or board[i][j] == '|':
                    moves.append((i, j))
        return moves
    
    def check_path(self, board, player):
        visited = set()
        
        if player == 'R':
            starts = [(0, j) for j in range(0, len(board[0]), 2) if board[0][j] == 'P']
            ends = [(len(board)-1, j) for j in range(0, len(board[0]), 2)]
        else:
            starts = [(i, 0) for i in range(0, len(board), 2) if board[i][0] == 'P']
            ends = [(i, len(board)-1) for i in range(0, len(board), 2)]
        
        def dfs(row, col):
            if (row, col) in visited:
                return False
            if (row, col) in ends:
                return True
            
            visited.add((row, col))
            
            directions = [(0, 2), (0, -2), (2, 0), (-2, 0)]
            
            for dr, dc in directions:
                new_row, new_col = row + dr, col + dc
                if 0 <= new_row < len(board) and 0 <= new_col < len(board):
                    if dr == 0 and dc == 2:
                        mid_row, mid_col = row, col + 1
                    elif dr == 0 and dc == -2:
                        mid_row, mid_col = row, col - 1
                    elif dr == 2 and dc == 0:
                        mid_row, mid_col = row + 1, col
                    elif dr == -2 and dc == 0:
                        mid_row, mid_col = row - 1, col
                    
                    if (board[new_row][new_col] == 'P' and 
                        board[mid_row][mid_col] == player and 
                        dfs(new_row, new_col)):
                        return True
            
            return False
        
        for start in starts:
            visited = set()
            if dfs(start[0], start[1]):
                return True
        
        return False
    
    def check_winner(self, board):
        if self.check_path(board, 'R'):
            return 'R'
        if self.check_path(board, 'B'):
            return 'B'
        return None
    
    def is_game_over(self, board):
        if self.check_winner(board) is not None:
            return True
        if len(self.get_available_moves(board)) == 0:
            return True
        return False
    
    def evaluate(self, board):
        if self.check_path(board, 'R'):
            return 100
        elif self.check_path(board, 'B'):
            return -100
        
        red_distance = self.calculate_distance(board, 'R')
        blue_distance = self.calculate_distance(board, 'B')
        
        return (blue_distance - red_distance) * 5
    
    def calculate_distance(self, board, player):
        if player == 'R':
            starts = [(0, j) for j in range(0, len(board[0]), 2) if board[0][j] == 'P']
            ends = [(len(board)-1, j) for j in range(0, len(board[0]), 2)]
        else:
            starts = [(i, 0) for i in range(0, len(board), 2) if board[i][0] == 'P']
            ends = [(i, len(board)-1) for i in range(0, len(board), 2)]
        
        if not starts:
            return 1000
        
        min_distance = float('inf')
        
        for start in starts:
            for end in ends:
                distance = abs(start[0] - end[0]) + abs(start[1] - end[1])
                min_distance = min(min_distance, distance)
        
        return min_distance // 2
    
    def minimax(self, board, depth, alpha, beta, is_maximizing):
        if depth == 0 or self.is_game_over(board):
            return self.evaluate(board)
        
        moves = self.get_available_moves(board)
        
        if not moves:
            return self.evaluate(board)
        
        if is_maximizing:
            best_score = -float('inf')
            for move in moves[:min(15, len(moves))]:
                row, col = move
                self.make_move(board, row, col, self.playerA)
                score = self.minimax(board, depth - 1, alpha, beta, False)
                self.undo_move(board, row, col)
                best_score = max(score, best_score)
                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break
            return best_score
        else:
            best_score = float('inf')
            for move in moves[:min(15, len(moves))]:
                row, col = move
                self.make_move(board, row, col, self.playerB)
                score = self.minimax(board, depth - 1, alpha, beta, True)
                self.undo_move(board, row, col)
                best_score = min(score, best_score)
                beta = min(beta, best_score)
                if beta <= alpha:
                    break
            return best_score
    
    def get_ai_move(self):
        if self.level == "easy":
            import random
            moves = self.get_available_moves(self.board)
            if moves:
                return random.choice(moves)
            return None
        elif self.level == "hard":
            best_score = -float('inf')
            best_move = None
            moves = self.get_available_moves(self.board)
            
            for move in moves[:min(10, len(moves))]:
                row, col = move
                self.make_move(self.board, row, col, self.playerA)
                score = self.minimax(self.board, 3, -float('inf'), float('inf'), False)
                self.undo_move(self.board, row, col)
                if score > best_score:
                    best_score = score
                    best_move = move
            
            return best_move
        return None
    
    def play(self):
        print("=" * 50)
        print("FENCES GAME")
        print("=" * 50)
        print(f"Board Size: {self.size}x{self.size}")
        print(f"AI Level: {self.level}")
        print(f"Red (R) starts from TOP, Blue (B) starts from LEFT")
        print("-" * 50)
        
        import random
        current_player = random.choice([self.playerA, self.playerB])
        
        if current_player == self.playerA:
            print("AI (Red) goes first!")
        else:
            print("You (Blue) go first!")
        
        while not self.is_game_over(self.board):
            self.display_board()
            
            if current_player == self.playerA:
                print("AI is thinking...")
                move = self.get_ai_move()
                if move:
                    row, col = move
                    self.make_move(self.board, row, col, self.playerA)
                    print(f"AI places fence at ({row}, {col})")
                    current_player = self.playerB
                else:
                    print("AI has no moves!")
                    break
            else:
                while True:
                    try:
                        print("\nPlace your fence (Blue):")
                        row = int(input(f"Enter row (0-{len(self.board)-1}): "))
                        col = int(input(f"Enter col (0-{len(self.board)-1}): "))
                        if self.is_valid_move(row, col):
                            self.make_move(self.board, row, col, self.playerB)
                            current_player = self.playerA
                            break
                        else:
                            print("Invalid move! Place on '-' or '|' positions only.")
                    except ValueError:
                        print("Please enter valid numbers!")
        
        self.display_board()
        winner = self.check_winner(self.board)
        
        if winner == self.playerA:
            print("=" * 50)
            print("AI (Red) wins! Connected top to bottom!")
            print("=" * 50)
        elif winner == self.playerB:
            print("=" * 50)
            print("Congratulations! You (Blue) win! Connected left to right!")
            print("=" * 50)
        else:
            print("=" * 50)
            print("It's a draw! No one connected their fences!")
            print("=" * 50)
        
        print("Game Over!")


if __name__ == "__main__":
    print("=" * 50)
    print("fence game with minmax alpha beta pruning")
    print("=" * 50)
    
    print("\nChoose difficulty:")
    print("1. Easy ")
    print("2. Hard ")
    
    difficulty_choice = input("Enter 1 or 2: ")
    
    if difficulty_choice == "1":
        level = "easy"
    elif difficulty_choice == "2":
        level = "hard"
    else:
        print("Invalid choice, defaulting to easy")
        level = "easy"
    
    print("\nChoose board size:")
    print("1. Small (3x3)")
    print("2. Medium (5x5)")
    print("3. Large (10x10)")
    
    size_choice = input("Enter 1, 2, or 3: ")
    
    if size_choice == "1":
        size = 3
    elif size_choice == "2":
        size = 5
    elif size_choice == "3":
        size = 10
    else:
        print("Invalid choice, defaulting to small (3x3)")
        size = 3
    
    print("\n" + "=" * 50)
    print(f"Starting game with {size}x{size} board on {level} mode")
    print("=" * 50)
    
    game = FencesGame(size, level)
    game.play()