n1 = float(input('Insira nota 1:'))
if n1 < 0 or n1 > 10:
    print(f'A nota 1 deve estar entre 0,00 e 10,00.')
else:
    n2 = float(input('Insira nota 2:'))
    if n2 < 0 or n2 > 10:
        print(f'A nota 2 deve estar entre 0,00 e 10,00.')
    else:
        média = ((n1 + n2) / 2).__round__(2)
        print(f'A média é de {média}!!!')