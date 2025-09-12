def create_start_board():
    return [
        ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'],
        ['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p'],
        ['.', '.', '.', '.', '.', '.', '.', '.'],
        ['.', '.', '.', '.', '.', '.', '.', '.'],
        ['.', '.', '.', '.', '.', '.', '.', '.'],
        ['.', '.', '.', '.', '.', '.', '.', '.'],
        ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'],
        ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R'],
    ]
def print_board():
    print (" a b c d e f g h")
    for i,row in enumerate(board):
        print(8-i," ".join(row),8 - i)
    print(" a b c d e f g h")
def parse_moves(): #Дописать функцию считывания хода
    return
def make_move(): #Дописать функцию совершения хода
    return
def play_game(): #Игра
    return