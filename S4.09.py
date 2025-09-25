print('manda aí uma temperatura em Celsius que eu devolvo em graus Kelvin:')
C = float(input())
K = C + 273.15
print(f'Aqui está: {K.__round__(2)}K')