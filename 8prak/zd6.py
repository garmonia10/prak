import random
tries = 3
zagadka = random.randint(1, 10)
print("Программа загадала число, попробуйте угадать! У вас 3 попытки")

while tries > 0:
    popitka = int(input("Ваше предположение: "))
    if popitka == zagadka:
        print("Вы угадали число!")
        break

    elif popitka < zagadka:
        print("Неверно. Подсказка: число больше")

    elif popitka > zagadka:
        print("Неверно. Подсказка: число меньше")
    tries -= 1
    print(f"У вас {tries} попытки")