valor = float(input('Insira valor numérico positivo ou negativo:'))

if valor >= 0:
    print(f'A raiz quadrada de {valor} é {(valor ** 0.5).__round__(2)}!!')
else:
    print(f'O quadrado de {valor} é {(valor ** 2).__round__(2)}!!')