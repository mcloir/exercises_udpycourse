n = 1
var = 0

while n < 11:
    num = int(input(f'Insira o valor {n}: '))
    n += 1
    var = var + num

print(f'A média dos valores: {(var / (n - 1)).__round__(2)}!!!')