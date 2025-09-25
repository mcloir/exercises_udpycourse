r = int(input('Digite a quantidade de repetições: '))
max = 0
rep = 0

for n in range(1, r + 1):
    num = int(input(f'Digite o número {n}: '))
    if num > max:
        max = num
        rep = 1
    elif num == max:
        rep += 1
        
    if rep == 1:
        print(f'O máximo é {max} e repetiu-se por {rep} vez')
    else:
        print(f'O máximo é {max} e repetiu-se por {rep} vezes')