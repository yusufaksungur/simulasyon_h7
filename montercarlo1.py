import random

def hilelizar(n):
    A = 0
    B = 0
    C = 0
    D = 0
    E = 0
    F = 0
    for i in range(n):
        x = random.randint(1, 6)
        if x == 1:
            A += 1
        elif x == 2:
            B += 1
        elif x == 3:
            C += 1
        elif x == 4:
            D += 1
        elif x == 5:
            E += 1
        else:
            F += 1

    toplam = A + B + C + D + E + F
    print(A / toplam)
    print(B / toplam)
    print(C / toplam)
    print(D / toplam)
    print(E / toplam)
    print(F / toplam)

hilelizar(3600000)
