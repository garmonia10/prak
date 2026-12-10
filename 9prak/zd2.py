while True:
    name = input("Введите имя участника: ")
    if name == "Александра":
        break

stage = 0
while True:
    name = input("Введите имя участника: ")
    if name == "Левон":
        break
    stage += 1

print(f"Между Александром и Левоном {stage} человек")