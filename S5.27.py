idade = int(input('Insira a idade do nadador:'))

if idade < 5:
    print('Idade inválida.')
elif idade >= 5 and idade <= 7:
    print('Infantil A')
elif idade > 7 and idade <= 10:
    print('Infantil B')
elif idade > 10 and idade <= 13:
    print('Juvenil A')
elif idade > 13 and idade <= 17:
    print('Juvenil B')
else:
    print('maiores de 18 anos')
