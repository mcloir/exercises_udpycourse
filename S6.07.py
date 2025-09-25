n = 1
soma = 0

while n < 11:
    num = int(input(f'Insira o valor inteiro positivo no. {n}: '))
    while num < 0:
        num = int(input(f'Insira o valor inteiro positivo no. {n}: '))
    n = n + 1
    soma += num
    print(f'Resultado da soma parcial: {soma}!!!')
print(f'Resultado da soma total: {soma}!!!')
print(f'A média aritmética é de {(soma / (n - 1)).__round__(2)}!!!')

