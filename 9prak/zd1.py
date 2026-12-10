n = int(input("Введите число n: "))

cond_1 = range(5, 10)
cond_2 = range(17, 38)
cond_3 = range(78, 88)
schet = 1

while schet != n:
    if n > 0 and schet not in cond_1 and schet not in cond_2 and schet not in cond_3:
        print(schet)
    schet += 1