d = float(input('Insira distância em quilômetros:'))
l = float(input('Insira o combustível gasto em litros:'))

consumo = (d / l).__round__(2)

if consumo < 8:
    print(f'Venda o carro, pois o consumo está em {consumo} km/l.')
elif consumo >= 8 and consumo <= 12:
    print(f'Carro econômico, pois o consumo está em {consumo} km/l.')
else:
    print(f'Super econômico, pois o consumo está em {consumo} km/l.')