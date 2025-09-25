num = int(input('Insira o número que deve ser inteiro e positivo: '))
soma = 0

while num < 0:
    num = int(input('Insira o número que deve ser inteiro e positivo: '))

for n in range(0, num + 1):
    print(n)
    soma += n
    print(f'Soma: {soma}')