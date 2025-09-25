x = float(input('Insira o número 1:'))
y = float(input('Insira o número 2:'))
z = float(input('Insira o número 3:'))
e = int(input('Selecione o modelo de cálculo de média:\n1 - geométrica\n2 - ponderada\n3 - harmônica\n4 - aritmética\nSeleção:'))
geo = 1
pon = 2
har = 3
ari = 4

if e == 1:
    print(f' O resultado da média geométrica é de {((x * y * z) ** (1 / 3)).__round__(2)}!!!')
elif e == 2:
    print(f' O resultado da média ponderada é de {((x + 2 * y + 3 * z) / 6).__round__(2)}!!!')
elif e == 3:
    print(f' O resultado da média harmônica é de {(1 / ((1 / x) + (1 / y) + (1 / z))).__round__(2)}!!!')
elif e == 4:
    print(f'O resultado da media aritmética é de {((x + y + z) / 3).__round__(2)}')
else:
    print('Seleção inválida')