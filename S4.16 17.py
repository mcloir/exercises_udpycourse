P = float(input('Dê-me um valor em polegadas que transformarei em centímetros:'))
C = P * 2.54
print(f'Seu resultado é {C.__round__(2)} centímetros')

C = float(input('Agora manda aí em centímetros que eu retoranrei em polegadas:'))
P = C / 2.54
print(f'Aqui está: {P.__round__(2)}"')
