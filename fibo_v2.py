a = 0
b = 3

# cetak 0 dan 3
print(a, b, end= " ")

# deret fibonacci  mulainya dari 1, 1
f1, f2 = 1, 1

for i in range(8): # totlal angka 10, sudah dicetak 2, sisa 8
    increment = 3 * f2
    next_value = b + increment

    print(next_value, end=" ")

    #update
    b = next_value
    f1, f2 = f2, f1 + f2