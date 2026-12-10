cush = int(input("Введите, сколько вы готовы заплатить ведьмаку: "))

moneta25 = 0
moneta10 = 0
moneta5 = 0
moneta1 = 0

while True: # можно и без цикла, но тема циклы
    moneta25 = cush // 25
    if moneta25 > 0:
        cush -= (moneta25*25)

    moneta10 = cush // 10
    if moneta10 > 0:
        cush -= (moneta10*10)

    moneta5 = cush // 5
    if moneta5 > 0:
        cush -= (moneta5*5)

    moneta1 = cush // 1
    if moneta1 > 0:
        cush -= moneta1
    break

print(moneta25)
print(moneta10)
print(moneta5)
print(moneta1)
print(f"Сумма монет: {moneta25+moneta10+moneta5+moneta1}")