"""
Tic Tac Toe - Terminal Game
Run with: python tictactoe.py
"""

def print_board(board):
    """Display the game board."""
    print("\n")
    for i in range(3):
        row = []
        for j in range(3):
            cell = board[i * 3 + j]
            row.append(cell if cell else str(i * 3 + j + 1))
        print(f"  {row[0]} | {row[1]} | {row[2]}")
        if i < 2:
            print(" ---|---|---")
    print("\n")

def check_winner(board, player):
    """Check if a player has won."""
    win_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]
    for combo in win_combinations:
        if all(board[i] == player for i in combo):
            return True
    return False

def check_draw(board):
    """Check if the game is a draw."""
    return all(cell != "" for cell in board)

def get_move(player, board):
    """Get a valid move from the player."""
    while True:
        try:
            move = input(f"Player {player}, enter your move (1-9): ")
            move = int(move) - 1
            if move < 0 or move > 8:
                print("Please enter a number between 1 and 9.")
            elif board[move] != "":
                print("That cell is already taken. Try again.")
            else:
                return move
        except ValueError:
            print("Invalid input. Please enter a number.")

def play_game():
    """Main game loop."""
    board = [""] * 9
    current_player = "X"
    scores = {"X": 0, "O": 0}

    print("\n" + "=" * 40)
    print("       TIC TAC TOE")
    print("=" * 40)
    print("\nEnter a number (1-9) to place your mark.")

    while True:
        print_board(board)
        move = get_move(current_player, board)
        board[move] = current_player

        if check_winner(board, current_player):
            print_board(board)
            print(f"🎉 Player {current_player} wins!")
            scores[current_player] += 1
            print(f"\nScore - X: {scores['X']} | O: {scores['O']}")

            if not play_again():
                break
            board = [""] * 9
            current_player = "X"
            continue

        if check_draw(board):
            print_board(board)
            print("It's a draw!")
            print(f"\nScore - X: {scores['X']} | O: {scores['O']}")

            if not play_again():
                break
            board = [""] * 9
            current_player = "X"
            continue

        current_player = "O" if current_player == "X" else "X"

    print("\nThanks for playing! Final Score - X: {}, O: {}".format(scores['X'], scores['O']))

def play_again():
    """Ask if players want to play again."""
    while True:
        answer = input("\nPlay again? (y/n): ").lower()
        if answer in ['y', 'yes']:
            return True
        if answer in ['n', 'no']:
            return False
        print("Please enter 'y' or 'n'.")

if __name__ == "__main__":
    play_game()
