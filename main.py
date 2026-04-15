print("Welcome to the Tic Tac Toe!\n")
print("Are you ready to play? 🌈\n")

board = ["1","2","3","4","5","6","7","8","9"]

def print_board(board):
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("----------")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("----------")
    print(f"{board[6]} | {board[7]} | {board[8]}\n")
print_board(board)

def three_in_a_row(board):
    return (
        # Reihen
            (board[0] == board[1] == board[2]) or
            (board[3] == board[4] == board[5]) or
            (board[6] == board[7] == board[8]) or

            # Spalten
            (board[0] == board[3] == board[6]) or
            (board[1] == board[4] == board[7]) or
            (board[2] == board[5] == board[8]) or

            # Diagonalen
            (board[0] == board[4] == board[8]) or
            (board[2] == board[4] == board[6])
    )


# 👉 HIER aufrufen!


print("Player X are you ready?\n")

game_is_going_on = True
current_player = "X"

while game_is_going_on:
    print(f"Player {current_player}'s turn")
    try:
        position = int(input("Choose your number between 1 - 9:\n"))

    except ValueError:
        print("Please enter a valid number!")
        continue

    if position not in range(1, 10):
        print("Please enter a number between 1 and 9!")
        continue
    index = position - 1

    if board[index] not in ["X", "O"]:
        board[index] = current_player
        print_board(board)

        # 👉 GEWINN prüfen
        if three_in_a_row(board):
            print(f"Player {current_player} wins!")
            game_is_going_on = False

        # 👉 UNENTSCHIEDEN prüfen
        elif all(field in ["X", "O"] for field in board):
            print("It's a draw!")
            game_is_going_on = False

        else:
            # 👉 Spieler wechseln
            if current_player == "X":
                current_player = "O"
            else:
                current_player = "X"

    else:
        print("Field already taken!")

#while True:
    # Eingabe
    # Zug machen
    # Board anzeigen

#while game_is_going_on:

    # 1. Spieler macht Zug

    # 2. Board aktualisieren

    # 3. 👉 GEWINN PRÜFEN
    # wenn ja → Spiel beenden

    # 4. 👉 UNENTSCHIEDEN prüfen
    # wenn ja → Spiel beenden

    # 5. Spieler wechseln


#CHECKLISTE:

#[ ] Board anzeigen
#[ ] Input verarbeiten
#[ ] Feld setzen
#[ ] Loop
#[ ] Spieler wechseln
#[ ] Gewinn prüfen


#kürzere Schreibweise
#if board[index] != "X" and board[index] != "O":
    #is same if board[index] not in ["X", "O"]:

#Feld 1 = Index 0

#continue bedeutet --> wieder zurück in Schleife