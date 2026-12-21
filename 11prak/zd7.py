numbers = [10, 20, 30, 40, 50]
a = int(input("Введите число: "))

if a in numbers:
    for i in range(len(numbers)):
        if numbers[i] == a:
            print(f"{i} - индекс числа")
else:
    print("Нет такого числа")