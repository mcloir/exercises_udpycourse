x = float(input('Insira primeiro número: '))
y = float(input('Insira segundo número: '))
z = float(input('Insira terceiro número: '))

if x > y and x > z and y > z:
    print(x, y, z)
elif x > y and x > z and y < z:
    print(x, z, y)
elif x < y and x > z and y > z:
    print(y, x, z)
elif x < y and x < z and y < z:
    print(z, y, x)
else:
    print(y, z, x)