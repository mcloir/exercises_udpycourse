sal = float(input('Insira a renda familiar:'))
prest = float(input('Insira o valor da prestação:'))

if prest > 0.2 * sal:
    print('Empréstimo não concedido.')
else:
    print('Empréstimo concedido.')