import tkinter as tk
from tkinter import messagebox

#$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
#$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
#$$$$$$$ Game File $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ 

BOARD_SIZE = 15 # Size of the Gomoku board (e.g., 15x15)
WIN_LENGTH = 5   # Number of pieces in a row to win

def Game():
    # Initialize board
    board = []
    for row in range(BOARD_SIZE):
        board.append([])
        for col in range(BOARD_SIZE):
            board[row].append('_')

    # Take type of Game
    print("if you want [Human vs. AI] press 0")
    print("if you want [AI vs. AI]    press 1")
    game_type = input()
    if game_type == '1':
        AI_vs_AI(board)
    else:
        human_char = input('Do you want to play as x or o? ').lower()
        while human_char not in ['x', 'o']:
            human_char = input('Please enter x or o: ').lower()
        Human_vs_AI(board, human_char)

# ================================================
def check_winner(board, character):
    for i in range(BOARD_SIZE):
        for j in range(BOARD_SIZE):
            # Horizontal check
            if j + WIN_LENGTH - 1 < BOARD_SIZE and all(board[i][j+k] == character for k in range(WIN_LENGTH)):
                return True
            # Vertical check
            if i + WIN_LENGTH - 1 < BOARD_SIZE and all(board[i+k][j] == character for k in range(WIN_LENGTH)):
                return True
            # Diagonal \
            if i + WIN_LENGTH - 1 < BOARD_SIZE and j + WIN_LENGTH - 1 < BOARD_SIZE and \
               all(board[i+k][j+k] == character for k in range(WIN_LENGTH)):
                return True
            # Diagonal /
            if i + WIN_LENGTH - 1 < BOARD_SIZE and j - WIN_LENGTH + 1 >= 0 and \
               all(board[i+k][j-k] == character for k in range(WIN_LENGTH)):
                return True
    return False

# ================================================
def winner(board):
    if check_winner(board, 'x'):
        return (1, 'x')
    elif check_winner(board, 'o'):
        return (1, 'o')
    else:
        return (0, 0)

# ================================================
def draw(board):
    for i in range(BOARD_SIZE):
        for j in range(BOARD_SIZE):
            if board[i][j] == '_':
                return 0
    return 1

# ================================================
def Stop(board):
    win_result = winner(board)
    if win_result[0]:
        print(f"{win_result[1]} has won!\n")
        return True
    elif draw(board):
        print('The game is a draw!\n')
        return True
    return False

# ================================================
def print_board(board):
    # Print column numbers (0 to BOARD_SIZE-1)
    print("   ", end="")
    for i in range(BOARD_SIZE):
        print(f"{i:2}", end=" ")
    print()
    # Print each row with row numbers
    for i in range(BOARD_SIZE):
        print(f"{i:2} ", end="")  # Print row number
        for cell in board[i]:
            print(cell, end=" ")  # Print each cell
        print()

# ================================================
def UtiliyFunction(board, player_char, opponent_char):
    count = 0
    size = len(board)
    directions = [
        (0, 1),  # →
        (1, 0),  # ↓
        (1, 1),  # ↘
        (1, -1)  # ↙
    ]

    for i in range(size):
        for j in range(size):
            for dx, dy in directions:
                line = []
                for k in range(WIN_LENGTH):
                    x = i + k * dx
                    y = j + k * dy
                    if 0 <= x < size and 0 <= y < size:  # Validation point
                        line.append((x, y))
                    else:
                        break
                if len(line) == WIN_LENGTH:
                    if all(board[r][c] == player_char or board[r][c] == '_' for r, c in line) and \
                       not any(board[r][c] == opponent_char for r, c in line):
                        count += 1
    return count

def generate_lines(board):
    lines = []
    for i in range(BOARD_SIZE):
        for j in range(BOARD_SIZE):
            if j + WIN_LENGTH <= BOARD_SIZE:
                lines.append([board[i][j + k] for k in range(WIN_LENGTH)])
            if i + WIN_LENGTH <= BOARD_SIZE:
                lines.append([board[i + k][j] for k in range(WIN_LENGTH)])
            if i + WIN_LENGTH <= BOARD_SIZE and j + WIN_LENGTH <= BOARD_SIZE:
                lines.append([board[i + k][j + k] for k in range(WIN_LENGTH)])
            if i + WIN_LENGTH <= BOARD_SIZE and j - WIN_LENGTH + 1 >= 0:
                lines.append([board[i + k][j - k] for k in range(WIN_LENGTH)])
    return lines

def evaluate_line(line, player_char, opponent_char):
    if line.count(player_char) == WIN_LENGTH:
        return 1000
    if line.count(opponent_char) == WIN_LENGTH:
        return -1000

    score = 0
    if line.count(player_char) == WIN_LENGTH - 1 and line.count('_') == 1:
        score += 100
    if line.count(opponent_char) == WIN_LENGTH - 1 and line.count('_') == 1:
        score -= 100
    if line.count(player_char) == WIN_LENGTH - 2 and line.count('_') == 2:
        score += 10
    if line.count(opponent_char) == WIN_LENGTH - 2 and line.count('_') == 2:
        score -= 10

    return score

def evaluate_board(board, player_char, opponent_char):
    if check_winner(board, player_char):
        return 1000
    if check_winner(board, opponent_char):
        return -1000

    score = 0
    for line in generate_lines(board):
        score += evaluate_line(line, player_char, opponent_char)
    return score

# ================================================
def minimax_AI_1(board, char='x', depth=3):
    best_score = float('-inf')
    best_move = None
    opponent = 'o' if char == 'x' else 'x'

    for i in range(BOARD_SIZE):
        for j in range(BOARD_SIZE):
            if board[i][j] == '_':
                board[i][j] = char
                score = minimax(board, depth - 1, False, char, opponent)
                board[i][j] = '_'
                if score > best_score:
                    best_score = score
                    best_move = (i, j)

    if best_move:
        board[best_move[0]][best_move[1]] = char
    return board

def minimax(board, depth, is_maximizing, player_char, opponent_char):
    result = winner(board)
    if result[0]:
        return 1000 if result[1] == player_char else -1000
    if draw(board) or depth == 0:
        return evaluate_board(board, player_char, opponent_char)

    if is_maximizing:
        max_eval = float('-inf')
        for i in range(BOARD_SIZE):
            for j in range(BOARD_SIZE):
                if board[i][j] == '_':
                    board[i][j] = player_char
                    eval_score = minimax(board, depth - 1, False, player_char, opponent_char)
                    board[i][j] = '_'
                    max_eval = max(max_eval, eval_score)
        return max_eval
    else:
        min_eval = float('inf')
        for i in range(BOARD_SIZE):
            for j in range(BOARD_SIZE):
                if board[i][j] == '_':
                    board[i][j] = opponent_char
                    eval_score = minimax(board, depth - 1, True, player_char, opponent_char)
                    board[i][j] = '_'
                    min_eval = min(min_eval, eval_score)
        return min_eval

# ================================================
def alphabeta_AI_2(board, char='o', depth=1):
    best_score = float('-inf')
    best_move = None
    opponent = 'x' if char == 'o' else 'o'

    for i in range(BOARD_SIZE):
        for j in range(BOARD_SIZE):
            if board[i][j] == '_':
                board[i][j] = char
                score = alphabeta(board, depth - 1, float('-inf'), float('inf'), False, char, opponent)
                board[i][j] = '_'
                if score > best_score:
                    best_score = score
                    best_move = (i, j)

    if best_move:
        board[best_move[0]][best_move[1]] = char
    return board

def alphabeta(board, depth, alpha, beta, is_maximizing, player_char, opponent_char):
    result = winner(board)
    if result[0]:
        return 1000 if result[1] == player_char else -1000
    if draw(board) or depth == 0:
        return evaluate_board(board, player_char, opponent_char)

    if is_maximizing:
        max_eval = float('-inf')
        for i in range(BOARD_SIZE):
            for j in range(BOARD_SIZE):
                if board[i][j] == '_':
                    board[i][j] = player_char
                    eval_score = alphabeta(board, depth - 1, alpha, beta, False, player_char, opponent_char)
                    board[i][j] = '_'
                    max_eval = max(max_eval, eval_score)
                    alpha = max(alpha, eval_score)
                    if beta <= alpha:
                        break
        return max_eval
    else:
        min_eval = float('inf')
        for i in range(BOARD_SIZE):
            for j in range(BOARD_SIZE):
                if board[i][j] == '_':
                    board[i][j] = opponent_char
                    eval_score = alphabeta(board, depth - 1, alpha, beta, True, player_char, opponent_char)
                    board[i][j] = '_'
                    min_eval = min(min_eval, eval_score)
                    beta = min(beta, eval_score)
                    if beta <= alpha:
                        break
        return min_eval

# ================================================
def Human_vs_AI(board, human_char):
    while True:
        print_board(board)
        # Human move
        try:
            inputs = input('Enter your move as ==> row column: ').split()
            x = int(inputs[0])
            y = int(inputs[1])
            if not (0 <= x < BOARD_SIZE and 0 <= y < BOARD_SIZE):
                print(f'Invalid move! Row and column must be between 0 and {BOARD_SIZE-1}.')
                continue
            if board[x][y] != '_':
                print('Invalid move! Cell already occupied.')
                continue
            board[x][y] = human_char
        except (ValueError, IndexError):
            print('Invalid input! Please enter two numbers (row column).')
            continue

        if Stop(board):
            print_board(board)
            break
        print_board(board)
        # AI move
        print("\nAI's move")
        computer_char = 'o' if human_char == 'x' else 'x'
        board = minimax_AI_1(board, computer_char, depth=1)

        if Stop(board):
            print_board(board)
            break

# ================================================
def AI_vs_AI(board):
    while True:
        print_board(board)
        print("\nAI 1 (minimax)'s move")
        board = minimax_AI_1(board, 'x', depth=1)
        if Stop(board):
            print_board(board)
            break

        print_board(board)
        print("\nAI 2 (alpha-beta)'s move")
        board = alphabeta_AI_2(board, 'o', depth=1)
        if Stop(board):
            print_board(board)
            break
    

#$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
#$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
#$$$$$ ==== GUI File ==== $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ 

Board_size = 15
winRequire = 5
cell = 47

class GUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Gomoku")
        self.root.configure(bg="white")
        self.center_window(300, 200)
        self.gameMode = None
        self.currentPlayer = None
        self.humanChar = None
        self.board = None
        self.canvas = None
        self.button_frame = None
        self.status_label = None
        self.setupGame()
        self.root.mainloop()

    def center_window(self, width, height):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def setupGame(self):
        self.button_frame = tk.Frame(self.root, bg="white")
        self.button_frame.pack(pady=10)
        tk.Label(self.button_frame, text="Gomoku", bg="white").pack(pady=5)
        tk.Button(self.button_frame, text="Human vs. AI", command=self.human_vs_ai).pack(pady=5)
        tk.Button(self.button_frame, text="AI vs. AI", command=self.ai_vs_ai).pack(pady=5)
        tk.Button(self.button_frame, text="Close", command=self.root.destroy).pack(pady=5)

    def clear_buttons(self):
        if self.button_frame:
            self.button_frame.destroy()
            self.button_frame = None

    def human_vs_ai(self):
        self.gameMode = 0
        char_window = tk.Toplevel(self.root)
        char_window.title("Select Character")
        char_window.configure(bg="white")
        screen_width = char_window.winfo_screenwidth()
        screen_height = char_window.winfo_screenheight()
        x = (screen_width - 300) // 2
        y = (screen_height - 200) // 2
        char_window.geometry(f"300x200+{x}+{y}")
        char_frame = tk.Frame(char_window, bg="white")
        char_frame.pack(pady=10)
        tk.Label(char_frame, text="Choose your character", bg="white").pack(pady=5)
        button_frame = tk.Frame(char_frame, bg="white")
        button_frame.pack()
        tk.Button(button_frame, text="Black", command=lambda: self.Setchar('x', char_window)).pack(side=tk.LEFT, padx=10)
        tk.Button(button_frame, text="White", command=lambda: self.Setchar('o', char_window)).pack(side=tk.LEFT, padx=10)

    def ai_vs_ai(self):
        self.gameMode = 1
        self.currentPlayer = 'x'
        self.clear_buttons()
        self.initialize_board()
        self.update_status()
        self.ai_move()

    def Setchar(self, symbol, w):
        self.humanChar = symbol
        self.currentPlayer = self.humanChar
        w.destroy()
        self.clear_buttons()
        self.initialize_board()
        self.update_status()

    def initialize_board(self):
        self.board = [['_' for _ in range(Board_size)] for _ in range(Board_size)]
        status_frame = tk.Frame(self.root, bg="white")
        mode_text = "Human vs. AI" if self.gameMode == 0 else "AI vs. AI"
        tk.Label(status_frame, text=f"Mode: {mode_text}", bg="white").pack(side=tk.LEFT, padx=5)
        self.status_label = tk.Label(status_frame, text="", bg="white")
        tk.Button(status_frame, text="Quit", command=self.root.destroy).pack(side=tk.RIGHT, padx=5)
        self.canvas = tk.Canvas(self.root, width=705, height=705, bg="burlywood")
        self.canvas.pack(pady=5)
        for i in range(16):
            x = i * 47
            y = i * 47
            self.canvas.create_line(0, y, 705, y, fill="black")
            self.canvas.create_line(x, 0, x, 705, fill="black")
        self.canvas.bind("<Button-1>", self.click)
        self.root.geometry("750x850")
        self.center_window(750, 850)
        self.status_label.pack(side=tk.LEFT, padx=5)
        status_frame.pack(pady=5)

    def update_status(self):
        if self.gameMode == 0:
            if self.currentPlayer == self.humanChar:
                text = f"Player {'Black' if self.humanChar=='x' else 'White'}'s Turn"
            else:
                text = "AI's Turn"
        else:
            text = f"AI ({'Black' if self.currentPlayer=='x' else 'White'})'s Turn"
        if self.status_label:
            self.status_label.config(text=text)

    def click(self, event):
        if self.gameMode == 1 or self.currentPlayer != self.humanChar:
            return
        row = event.y // cell
        col = event.x // cell
        if not (0 <= row < Board_size and 0 <= col < Board_size):
            messagebox.showerror("Invalid Move", "Move is outside the board!")
            return
        if self.board[row][col] != '_':
            messagebox.showerror("Invalid Move", "Cell is not valid")
            return
        self.board[row][col] = self.humanChar
        self.draw(row, col, self.humanChar)
        self.currentPlayer = 'o' if self.humanChar == 'x' else 'x'
        self.update_status()
        if self.gameMode == 0 and not self.check_game_over():
            self.ai_move()

    def draw(self, row, col, char):
        x = col * cell + cell // 2
        y = row * cell + cell // 2
        r = cell // 3
        if char == 'x':
            piece = self.canvas.create_oval(x - r, y - r, x + r, y + r, fill="black")
        else:
            piece = self.canvas.create_oval(x - r, y - r, x + r, y + r, fill="white")
        self.canvas.addtag_withtag(f"piece_{row}_{col}", piece)

    def ai_move(self):
        if self.gameMode == 0:
            aiChar = 'o' if self.humanChar == 'x' else 'x'
            self.board = minimax_AI_1(self.board, aiChar, 1)
            for i in range(Board_size):
                for j in range(Board_size):
                    if self.board[i][j] == aiChar and not self.canvas.find_withtag(f"piece_{i}_{j}"):
                        self.draw(i, j, aiChar)
            self.currentPlayer = self.humanChar
        elif self.gameMode == 1:
            if self.currentPlayer == 'x':
                self.board = minimax_AI_1(self.board, 'x', 1)
                aiChar = 'x'
            else:
                self.board = alphabeta_AI_2(self.board, 'o', 1)
                aiChar = 'o'
            for i in range(Board_size):
                for j in range(Board_size):
                    if self.board[i][j] == aiChar and not self.canvas.find_withtag(f"piece_{i}_{j}"):
                        self.draw(i, j, aiChar)
            self.currentPlayer = 'o' if self.currentPlayer == 'x' else 'x'
        self.update_status()
        if not self.check_game_over() and self.gameMode == 1:
            self.root.after(1000, self.ai_move)

    def check_game_over(self):
        win_result = winner(self.board)
        if win_result[0]:
            winnerchar = win_result[1]
            messagebox.showinfo("Game Over", f"{winnerchar.upper()} has won!")
            self.root.destroy()
            return True
        if draw(self.board):
            messagebox.showinfo("Game Over", "The game is a draw!")
            self.root.destroy()
            return True
        return False

GUI()