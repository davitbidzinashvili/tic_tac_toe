import math

def create_board():
    return [[' ' for _ in range(3)] for _ in range(3)]

def print_board(board):
    print()
    for i, row in enumerate(board):
        print(" | ".join(row))
        if i < 2:
            print("-" * 5)
    print()

def check_winner(board, player):
    """Check if the given player has won."""
    # Rows
    for row in board:
        if all(cell == player for cell in row):
            return True
    # Columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    # Diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True
    return False

def is_board_full(board):
    return all(board[r][c] != ' ' for r in range(3) for c in range(3))

def get_empty_cells(board):
    return [(r, c) for r in range(3) for c in range(3) if board[r][c] == ' ']

def minimax(board, is_maximizing):
    if check_winner(board, 'X'):
        return 10
    if check_winner(board, 'O'):
        return -10
    if is_board_full(board):
        return 0

    if is_maximizing:
        best = -math.inf
        for r, c in get_empty_cells(board):
            board[r][c] = 'X'
            score = minimax(board, False)
            board[r][c] = ' '
            best = max(best, score)
        return best
    else:
        best = math.inf
        for r, c in get_empty_cells(board):
            board[r][c] = 'O'
            score = minimax(board, True)
            board[r][c] = ' '
            best = min(best, score)
        return best

def ai_best_move(board):
    best_score = -math.inf
    best_move = None
    for r, c in get_empty_cells(board):
        board[r][c] = 'X'
        score = minimax(board, False)
        board[r][c] = ' '
        if score > best_score:
            best_score = score
            best_move = (r, c)
    return best_move

def get_human_move(board):
    while True:
        try:
            pos = int(input("O's move (row,col): ").strip())
            # Accept format: single digit 1-9
            if 1 <= pos <= 9:
                r, c = (pos - 1) // 3, (pos - 1) % 3
                if board[r][c] == ' ':
                    return r, c
                else:
                    print("That cell is already taken. Try again.")
            else:
                print("Enter a number between 1 and 9.")
        except ValueError:
            # Also accept "row,col" format like shown in sample
            try:
                inp = input("  (or enter as row,col like 2,1): ").strip()
                parts = inp.split(',')
                r, c = int(parts[0]) - 1, int(parts[1]) - 1
                if 0 <= r < 3 and 0 <= c < 3 and board[r][c] == ' ':
                    return r, c
                else:
                    print("Invalid or occupied cell.")
            except:
                print("Invalid input. Enter a number 1-9.")

def main():
    print("=" * 35)
    print("   TIC-TAC-TOE  —  AI is X (first)")
    print("=" * 35)
    print("Board positions:")
    print(" 1 | 2 | 3")
    print("---+---+---")
    print(" 4 | 5 | 6")
    print("---+---+---")
    print(" 7 | 8 | 9")
    print("\nAI plays X and always goes first.")
    print("You play O. Enter position number (1-9).\n")

    board = create_board()

    print("Game starts:")
    print_board(board)

    while True:
        # AI's turn (X)
        r, c = ai_best_move(board)
        board[r][c] = 'X'
        print(f"X's move: position {r*3+c+1}  (row {r+1}, col {c+1})")
        print_board(board)

        if check_winner(board, 'X'):
            print("X wins! (AI wins)")
            break
        if is_board_full(board):
            print("It's a draw!")
            break

        # Human's turn (O)
        print("Your turn (O). Enter position (1-9):", end=" ")
        try:
            pos = int(input().strip())
            if 1 <= pos <= 9:
                r2, c2 = (pos - 1) // 3, (pos - 1) % 3
                if board[r2][c2] == ' ':
                    board[r2][c2] = 'O'
                else:
                    print("Cell taken! You forfeit your turn.")
                    continue
            else:
                print("Invalid input. You forfeit your turn.")
                continue
        except ValueError:
            print("Invalid input. You forfeit your turn.")
            continue

        print(f"O's move (row,col): {r2+1},{c2+1}")
        print_board(board)

        if check_winner(board, 'O'):
            print("O wins! (Human wins — this should never happen against optimal AI!)")
            break
        if is_board_full(board):
            print("It's a draw!")
            break

if __name__ == "__main__":
    main()
