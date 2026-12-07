chisla = []
while True:
    new_num = int(input("Введите ещё один член последовательности, который >= 2, для остановки введите 0: "))
    if new_num == 0:
        break
    if new_num >=2:
        chisla.append(new_num)
    else:
        print("Неверный ввод")

end1 = max(chisla)
chisla.remove(end1)
end2 = max(chisla)

print(f"{end1} - самое большое число последовательности")
print(f"{end2} - второе самое большое число последовательности")