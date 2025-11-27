import os
import random 

statistic_dir = "tic_tac_toe_statistic"
statistic_file = os.path.join(statistic_dir, "tic_tac_toe_statistic.txt")

def create_directory():
    if not os.path.exists("tic_tac_toe_statistic"):
        os.makedirs("tic_tac_toe_statistic")

def save_statistic(result: str):
    with open (statistic_file, "a") as f:
        f.write(f"{result}\n")

def field_size():
    while True:
        try:
            size = int(input("Введите размер игрового поля (от 3 до 9): "))
            if 3 <= size <= 9:
                return size
            else:
                print("Неправильный размер, попробуйте еще раз")
        except ValueError:
            print("Неправильный ввод. Введите число")

def initialize_field(size: int):
    return [["." for _ in range (size)] for _ in range (size)]

def print_field(field: list):
    for i, row in enumerate(field, start = 1):
        print(" ".join(row))
    print()

def check_win(field: list, player: str):
    size = len(field)
    for i in range(size):
        if all(cell == player for cell in field[i]) or all(field[j][i] == player for j in range(size)):
            return True
    if all(field[i][i] == player for i in range(size)) or all(field[i][size - 1 - i] == player for i in range(size)):
        return True
    return False

def is_draw(field: list):
    return all(cell != "." for row in field for cell in row)

def player_move(field: list, player: str):
    size = len(field)
    while True:
        try:
            row, col = map(int, input(f"Ход игрока {player}. Введите ряд и колонку (Например, 1 2): ").split())
            if 1 <= row <= size and 1 <= col <= size and field[row-1][col-1] == ".":
                field[row-1][col-1] = player
                break
            else:
                print("Неправильный ход. Попробуйте еще раз")
        except ValueError:
            print("Неправильный ввод. Введите два числа")

def robot_move(field: list, player: str):
    size = len(field)
    opponent = "X" if player == "O" else "O"
    for i in range(size):
        for j in range(size):
            if field[i][j] == ".":
                field[i][j] = player
                if check_win(field, player):
                    return
                field[i][j] = "."
    for i in range(size):
        for j in range(size):
            if field[i][j] == ".":
                field[i][j] = opponent
                if check_win(field, opponent):
                    field[i][j] = player
                    return
                field[i][j] = "."
    while True:
        i, j = random.randint(0, size - 1), random.randint(0, size - 1)
        if field[i][j] == ".":
            field[i][j] = player
            return

            
def play_game(mode: str):
    size = field_size()
    field = initialize_field(size)
    players = ["X", "O"]
    current_player = random.choice(players)
    while True:
        print_field(field)
        if current_player == "X":
            print("Ход X")
            player_move(field, "X")
        else:
            if mode == "robot":
                print("Ход O (Робот)")
                robot_move(field, "O")
            else:
                print("Ход O")
                player_move(field, "O")
        if check_win(field, current_player):
            print_field(field)
            print(f"Победа игрока {current_player}")
            save_statistic(f"Победа игрока {current_player}")
            break
        elif is_draw(field):
            print_field(field)
            print("Ничья")
            save_statistic("Ничья")
            break
        current_player = "O" if current_player == "X" else "X"

def main():
    create_directory()
    print("Крестики-нолики")
    while True:
        mode = input("Выберите версию игры (1 - Игрок против Игрока, 2 - игрок против Робота): ")
        if mode == "1":
            play_game("player")
        elif mode == "2":
            play_game("robot")
        else:
            print("Неправильный выбор. Попробуйте еще раз")
            continue
        if input("Хотите сыграть еще раз? (да/нет): ").lower() != "да":
            break

if __name__ == "__main__":
    main()
