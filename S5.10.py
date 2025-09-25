h = float(input('Insira a altura (em metros):'))
sexo = input('Informe o sexo (m - masculino ou F - feminino:')

sexot = 'm'

if sexo == 'm':
    print(f'O peso ideal é de {((72.7 * h) - 58).__round__(2)}!!!')
elif sexo == 'f':
    print((f'O peso ideal é de {((62.1 * h) - 44.7).__round__(2)}!!!'))
else:
    print('Sexo inválido.')