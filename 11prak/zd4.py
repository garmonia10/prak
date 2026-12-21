dva = 0
pat = 0

marks = [5, 4, 3, 5, 2, 5, 4, 3, 5, 5]
for i in marks:
    if i == 5:
        pat += 1
    if i == 2:
        dva += 1
print(dva)
print(pat)