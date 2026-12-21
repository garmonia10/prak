import random
spisok = []

for i in range(5):
    spisok.append(random.randint(0,100))
num1 = max(spisok)
num2 = min(spisok)
index1 = spisok.index(num1)
index2 = spisok.index(num2)
print(spisok)

spisok[index1] = num2
spisok[index2] = num1

print(spisok)