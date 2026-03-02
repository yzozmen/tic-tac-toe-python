import random

# Başlangıç tahtası (ortada X)
board = [1, 2, 3, 4, 'X', 6, 7, 8, 9]


def display(board):
    print("+-------+-------+-------+")
    print("|   ", board[0], " |   ", board[1], " |   ", board[2], " |")
    print("|-------+-------+-------|")
    print("|   ", board[3], " |   ", board[4], " |   ", board[5], " |")
    print("|-------+-------+-------|")
    print("|   ", board[6], " |   ", board[7], " |   ", board[8], " |")
    print("+-------+-------+-------+")


def user_move(board):
    while True:
        move = int(input("Your move (1-9): "))
        if move >= 1 and move <= 9:
            if board[move - 1] != 'X' and board[move - 1] != 'O':
                board[move - 1] = 'O'
                break
            else:
                print("Square already taken!")
        else:
            print("Invalid number!")


def computer_move(board):
    free = []
    for i in range(9):
        if board[i] != 'X' and board[i] != 'O':
            free.append(i)

    if free:
        move = random.choice(free)
        board[move] = 'X'


def winner(board):
    win_positions = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    for a, b, c in win_positions:
        if board[a] == board[b] == board[c]:
            print("Winner:", board[a])
            return True

    return False


def tie(board):
    for i in range(9):
        if board[i] != 'X' and board[i] != 'O':
            return False
    print("Tie!")
    return True


# OYUN DÖNGÜSÜ
while True:
    display(board)

    if winner(board) or tie(board):
        break

    user_move(board)

    if winner(board) or tie(board):
        display(board)
        break

    computer_move(board)