print('Sabendo-se que a equação de 2º grau é representada por ax² + bx + c = 0, \nDefina:')
a = float(input('Valor de a (deve-ser diferente de 0):'))
b = float(input('Valor de b:'))
c = float(input('Valor de c:'))

delta = b ** 2 - 4 * a * c
x1 = (- b + delta ** (1 / 2)) / (2 * a)
x2 = (- b - delta ** (1 / 2)) / (2 * a)

print(delta, x1, x2)

if a == 0:
    print('Não é uma equação de 2º grau.')
elif delta < 0:
    print(f'Delta = {delta}, logo não existe raiz real.')
elif delta == 0:
    print(f'A raiz da equação de 2º grau ({a})x² + ({b})x + ({c}) = 0 é {x1}!')
else:
    if (a * x1 ** 2 + b * x1 + c).__round__(4) == (a * x2 ** 2 + b * x2 + c).__round__(4):
        print(f'As raíses da equação de 2º grau ({a})x² + ({b})x + ({c}) = 0 são {x1} e {x2}!')
    else:
        print('Erro neste caralho...')
