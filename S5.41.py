peso = float(input('Insira o peso em quilos: '))
altura = float(input('Insira a altura em metros: '))

imc = (peso / altura ** 2).__round__(1)

if imc <= 18.5:
    print(f'IMC {imc} - Abaixo do peso.')
elif imc > 18.5 and imc <= 24.9:
    print(f'IMC {imc} - Saudável.')
elif imc > 24.9 and imc <= 29.9:
    print(f'IMC {imc} - Peso em excesso.')
elif imc > 29.9 and imc <= 34.9:
    print(f'IMC {imc} - Obesidade grau I.')
elif imc > 34.9 and imc <= 39.9:
    print(f'IMC {imc} - Obesidade grau II (severa).')
else:
    print(f'IMC {imc} - Obesidade grau III (morbida)')

