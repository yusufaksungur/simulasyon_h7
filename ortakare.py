def OrtaKare(b, sayac):
    kare = b * b
    dizi = []

    while sayac > 1:
        usayi = str(kare)


        if len(usayi) < b*2:
            usayi = "0" + usayi


        ys = usayi[int(len(str(b)) / 2) : int(len(str(b)) / 2) + len(str(b))]

        dizi.append(ys)

        kare = int(ys) * int(ys)
        sayac -= 1

    return dizi
b = int(input("Başlangıç sayısını girin : "))
sayac = int(input("Kaç sayı üretilecek? "))

sonuc = OrtaKare(b, sayac)

print("Üretilen sayılar:")
for e in sonuc:
    print(e)