a = float(input('Quanto jogador 1 investiu?'))
b = float(input('Quanto jogador 2 investiu?'))
c = float(input('Quanto jogador 3 investiu?'))
premio = float(input('Qual foi o valor do prêmio?'))

ap100 = a / (a + b + c)
bp100 = b / (a + b + c)
cp100 = c / (a + b + c)

print(f'Os valores individuais foram: \nPrêmio Jogador 1: R${(ap100 * premio).__round__(2)}!!! \nPrêmio Jogador 2: R${(bp100 * premio).__round__(2)}!!! \nPrêmio Jogador 3: R${(cp100 * premio).__round__(2)}!!!')