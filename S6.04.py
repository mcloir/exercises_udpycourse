""""
num = 0

while num < 100000:
    print(num)
    num += 1000
"""
for n in range(0, 10000 + 1000, 1000):
    if n == 100000:
        break
    else:
        print(n)