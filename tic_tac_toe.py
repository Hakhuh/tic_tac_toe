from random import randint  # для выбора бота
from time import sleep  # для более плавной игры
line1 = [" ", "|", " ", "|", " "]  # линия  разделенная палочкой
linelow1 = ["̅", " ", "̅", " ", "̅"]  # линия с надчеркиваниями, используется только в выводе
line2 = [" ", "|", " ", "|", " "]
linelow2 = ["̅", " ", "̅", " ", "̅"]
line3 = [" ", "|", " ", "|", " "]
lines = [line3, line2, line1]

def get_crest(x, y):  # функция для введения в линии крестик от игрока
    x -= 1  # для правильного выбора линии
    if not 0 <= x <= 2:  # если x меньше 0 или больше 2 (ввод от игрока - меньше 1 или больше 3)
        return False
    if not 1 <= y <= 3:  # почти тоже самое но с y
        return False
    if y == 1 or y == 3:
        y += y - 2  # для правильного выбора места в списках линий
    if lines[x][y] == " ":  # если место не занято
        lines[x][y] = "X"
        return True
    else:
        print("Это место уже занято!")
        return False

def get_zero(x, y):
    x -= 1
    if y == 1 or y == 3:
        y += y - 2
    if lines[x][y] == " ":
        lines[x][y] = "0"
        return True
    else:
        return False
    
def are_won(sym):
    coords1 = [False, False, False]
    coords2 = [False, False, False]
    coords3 = [False, False, False]
    coords = [coords1, coords2, coords3]
    for x in range(3):
        for y in range(0, 5, 2):
            if lines[x][y] == sym:
                y = int(y / 2)
                coords[x][y] = True
    if (coords[0][0] and coords[0][1] and coords[0][2]) or (coords[1][0] and coords[1][1] and coords[1][2]) or (coords[2][0] and coords[2][1] and coords[2][2]):
        return True  # если победа по горизонстали
    elif (coords[0][0] and coords[1][0] and coords[2][0]) or (coords[0][1] and coords[1][1] and coords[2][1]) or (coords[0][2] and coords[1][2] and coords[2][2]):
        return True  # если победа по вертикали
    elif (coords[0][0] and coords[1][1] and coords[2][2]) or (coords[0][2] and coords[1][1] and coords[2][0]):
        return True  # если победа по диагонали
    return False  # если нету победы


def print_lines():  # выводит доску крестиков-ноликов
    print()
    print(*line1)
    print(*linelow1)
    print(*line2)
    print(*linelow2)
    print(*line3)
    print()

def user_input():
    while True:
        try:
            x = int(input("Введите координату по x (от 1 до 3): "))
            y = int(input("Введите координату по y (от 1 до 3): "))
        except ValueError:
            print("Вводите только числа!")
            continue
        return x, y

def bot_choice():
    return randint(1, 3), randint(1, 3)

print("Привет! Это игра крестики-нолики, сделай свой ход!")
print("(Координата по x - столбцы, координата по y - клетка в выбранном столбце)")
print_lines()
print("Вы - крестик, ваш соперник (бот) - нолик, вы ходите первым")
cnt = 0  # счетчик ходов
while cnt < 9:  
    print("Делайте свой ход!")
    x, y = user_input()
    if not get_crest(x, y):  # если функция вернула False
        print("Вы что-то ввели неправильно, попробуйте снова!")
        continue
    print_lines()
    cnt += 1
    if cnt >= 5:  # если счетчик больше или равен пяти начинает проверять на победу
        if are_won("X"):
            print("Вы победили этого бота! Вы молодец!")
            break
    if cnt == 9:  # равен 9 если все клетки заполнены
        print("Ничья =( Попробуйте снова!")
        break
    sleep(0.3)
    print("Бот делает ход...")
    sleep(1)
    while True:
        x, y = bot_choice()
        if not get_zero(x, y):  # если на выборе бота уже есть символ бот выбирает заново
            continue
        print_lines()
        cnt  += 1
        break
    if cnt >= 5:
        if are_won("0"):
            print("Бот победил вас :(. В следующий раз повезет!")
            break