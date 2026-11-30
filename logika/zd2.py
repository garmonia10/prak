chisla_a = int(input("Введите число А: "))
chisla_b = int(input("Введите число В: "))

chisla_b+=1 # так как счёт идёт не всегда от нуля, а в задаче не сказано ничего про границы

result_a = 0
result_b = 0

if chisla_a % 2 == 0:
    print("Чётные числа")
    for i in range(chisla_a, chisla_b, 2):
        print(i)
        result_b+=i

    print("НЕЧётные числа")
    for i in range(chisla_a+1, chisla_b, 2):
        print(i)
        result_a+=i
else:
    print("НЕЧётные числа")
    for i in range(chisla_a, chisla_b, 2):
        print(i)
        result_a+=i

    print("Чётные числа")
    for i in range(chisla_a+1, chisla_b, 2):
        print(i)
        result_b+=i

print(f"Нечётные: {result_a}\nЧётные:{result_b}\n")

if result_a > result_b:
    print("Нечётных больше")
    print(f"{result_a} - {result_b} = {result_a - result_b}")
else:
    print("Чётных больше")
    print(f"{result_b} - {result_a} = {result_b - result_a}")