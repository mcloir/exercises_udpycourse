num = int(input('Insira o número que deve ser positivo e ímpar: '))

while num % 2 == 0 or num < 0:
    num = int(input('Insira o número que deve ser positivo e ímpar: '))

for n in range(1, num):
    if n % 2 != 0:
        print(n)

