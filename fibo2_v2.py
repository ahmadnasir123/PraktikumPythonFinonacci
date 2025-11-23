def fib_step(jumlah_baris):
    # simpan deret fibonacci 
    fib = [0,1]

    # loop fibonacci
    for i in range(20):
        fib.append(fib[-1]+ fib[-2])

    # pola jumlah angka tiap baris 
    pola = [1, 3 , 4, 5, 5, 6]

    for i in range(jumlah_baris):
        jumlah_angka = pola[i]
        print(*fib[:jumlah_angka])

fib_step(6)