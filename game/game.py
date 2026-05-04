board = [" " for _ in range(9)]

def print_board():
    for i in range(3):
        print(board[i*3] + " | " + board[i*3+1] + " | " + board[i*3+2])
        if i < 2:
            print("--+---+--")

def check_winner(player):
    win_conditions = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for condition in win_conditions:
        if all(board[i] == player for i in condition):
            return True
    return False

def game():
    current = "X"
    for turn in range(9):
        print_board()
        move = int(input(f"Player {current}, choose 0-8: "))
        if board[move] == " ":
            board[move] = current
            if check_winner(current):
                print_board()
                print(f"Player {current} wins!")
                return
            current = "O" if current == "X" else "X"
        else:
            print("Invalid move!")

    print("It's a draw!")

game()
