num = 179
schet = 0
chr = {"0":'X', "1":'Y', "2":'Z'}

def to_ternary(n: int) -> str: # интнернет код по смене СС
    if n == 0:
        return "0"
    res = ""
    while n > 0:
        res = str(n % 3) + res
        n //= 3
    return res

num3 = to_ternary(179)
print(num3)
for i in num3:
    print(chr[str(i)], end="")



#Всего 5 разрядов, значит у меня будет 5 циклов.
#while schet != num:
#    for i in range(3):
#        print(chars[i], end="")
#
#        for i2 in range(3):
#            print(chars[i2], end="")
#
#            for i3 in range(3):
#                print(chars[i3], end="")
#
#                for i4 in range(3):
#                    print(chars[i4], end="")
#
#                    for i5 in range(3):
#                        print(chars[i5], end="")
#                        schet+=1
#                        time.sleep(0.1)
#                    print()
# Ответ: ZXYZZ