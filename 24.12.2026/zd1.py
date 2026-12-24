price_str = "100 50 200 150 75 300"
splited_price_str = price_str.split(" ")
print(splited_price_str)

new_spisok = []
for i in splited_price_str:
    new_spisok.append(int(i))
print(new_spisok)

new_spisok.remove(300)
print(new_spisok)

new_spisok.append(int(max(new_spisok)*0.5))
print(new_spisok)

new_spisok.sort()
print(new_spisok)

for i in new_spisok:
    print(i, end=", ")

print()
print(sum(new_spisok)/len(new_spisok))