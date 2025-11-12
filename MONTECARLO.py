import random

def MCarlo(n):
    A = 0
    B = 0
    for i in range(n):
        x = 10 * random.random()
        y = 10 * random.random()

        if (x ** 2 + y ** 2) <= 1:
            B += 1
        elif (x ** 2 + y ** 2) < 9 and (x ** 2 + y ** 2) >= 4: #elif (x ** 2 + y ** 2) < 9: olursa sadece çıktı 9 a daha yakın olur
            A += 1

    sonuc = A / B
    print(A)
    print(B)
    print(sonuc)

MCarlo(100000)