import os
print("Welcome to the Tic Tac Toe!\n")
print("Are you ready to play? 🌈\n")


def clear_screen():
    print("\n" * 50)


def print_board(board):
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("\n")


def three_in_a_row(board):
    return (
        (board[0] == board[1] == board[2]) or
        (board[3] == board[4] == board[5]) or
        (board[6] == board[7] == board[8]) or
        (board[0] == board[3] == board[6]) or
        (board[1] == board[4] == board[7]) or
        (board[2] == board[5] == board[8]) or
        (board[0] == board[4] == board[8]) or
        (board[2] == board[4] == board[6])
    )


def is_draw(board):
    return all(field in ["X", "O"] for field in board)


def play_game():
    board = ["1","2","3","4","5","6","7","8","9"]
    current_player = "X"
    game_is_running = True

    while game_is_running:
        print_board(board)

        print(f"Player {current_player}'s turn")

        try:
            position = int(input("Choose a number (1-9): "))
        except ValueError:
            print("❌ Invalid input!")
            continue

        if position not in range(1, 10):
            print("❌ Please choose 1-9!")
            continue

        index = position - 1

        if board[index] in ["X", "O"]:
            print("❌ Field already taken!")
            continue

        board[index] = current_player

        if three_in_a_row(board):
            print_board(board)
            print(f"🏆 Player {current_player} wins!")
            game_is_running = False

        elif is_draw(board):
            print_board(board)
            print("🤝 It's a draw!")
            game_is_running = False

        else:
            current_player = "O" if current_player == "X" else "X"


def main_menu():
    while True:
        clear_screen()
        print("🎮 TIC TAC TOE")
        print("================")
        print("1. Start Game")
        print("2. Exit")

        choice = input("\nChoose option: ")

        if choice == "1":
            play_game()
            input("\nPress Enter to return to menu...")

        elif choice == "2":
            print("Goodbye 👋")
            break

        else:
            print("❌ Invalid choice!")


main_menu()