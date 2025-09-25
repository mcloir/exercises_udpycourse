contador = 0

for n in range(1, 100):
    if contador == 5:
        break
    else:
        if n % 3 == 0:
            print(n)
            contador = contador + 1
