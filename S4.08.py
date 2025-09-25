print('manda aí uma temperatura em graus Kelvin que eu devolvo em Celsius:')
K = float(input())
C = K - 273.15
print(f'Aqui está: {C.__round__(2)}°C')
