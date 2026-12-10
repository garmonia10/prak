dano = str(int(input("Введите любое число: ")))

troiki = 0
last_cifra = 0
chetnie_num = 0
suma_cifr_more_than_5 = 0
umnojenie_more_than_7 = 1
cifri_ot_0_do_5 = 0


troiki = len(dano.split("3"))

last_cifra = len(dano.split(dano[-1]))

for i in dano:
    if i % 2 == 0:
        chetnie_num += 1

for i in dano:
    if int(i) > 5:
        suma_cifr_more_than_5 += i

count = 0
for i in dano:
    if int(i) > 7:
        count += 1
if count == 1:
    pass
else:
    pass


for i in dano:
    if int(i) > 7:
        count +=1

if count == 0:
    pass
elif count == 1:
    pass
