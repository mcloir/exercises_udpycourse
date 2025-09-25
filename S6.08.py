n = 1
maior = 0
menor = 0

while n < 11:
    num = int(input(f'Insira o valor inteiro positivo no. {n}: '))
    if n == 1:
        maior = num
        menor = num
    if num > maior:
        maior = num
    elif num < menor:
        menor = num
    n += 1

print(maior, menor)
    