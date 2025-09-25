c1 = float(input('Insira o valor do cateto 1:'))
c2 = float(input('Insira o valor do cateto 2:'))
h = (c1 ** 2 + c2 ** 2) ** (1 / 2)
print(f'O valor da hipotenusa deste triângulo é de {h.__round__(2)}!!!')