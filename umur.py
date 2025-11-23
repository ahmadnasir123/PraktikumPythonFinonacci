umur = int (input("masukkan umur anda : "))

if umur <= 12 :
    print("masa kecil yang bahagia")
elif umur in range (13, 20) :
    print("Kamu seorang remaja!")
else: 
    print("Saatnya menjadi dewasa")