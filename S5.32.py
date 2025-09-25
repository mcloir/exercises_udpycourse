pedido = int(input('Menu:\nCachorro Quente-----100\nBauru Simples-------101\nBauru com ovo-------102\nHamburger-----------103\nCheeseburger--------104\nSuco----------------105\nRefrigerante--------106\nInsira o número do seu pedido: '))
quantidade = int(input('Quantidade de itens: '))

if pedido == 100:
    print(f'Seu pedido total foi R${quantidade * 1.20}!')
elif pedido == 101:
    print(f'Seu pedido total foi R${quantidade * 1.30}!')
elif pedido == 102:
    print(f'Seu pedido total foi R${quantidade * 1.50}!')
elif pedido == 103:
    print(f'Seu pedido total foi R${quantidade * 1.20}!')
elif pedido == 104:
    print(f'Seu pedido total foi R${quantidade * 1.70}!')
elif pedido == 105:
    print(f'Seu pedido total foi R${quantidade * 2.20}!')
elif pedido == 106:
    print(f'Seu pedido total foi R${quantidade * 1.00}!')
else:
    print('Código errado')