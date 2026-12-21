
slovo = list(input("Введите слово: ").lower())
pacana = slovo[::-1]
if pacana == slovo:
    print("Это палиндром")
else:
    print("Не палиндром")

