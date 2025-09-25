pant = float(input('Insira o preço: '))

if pant <= 50:
    print(pant * (1 + 0.05))
    if (pant * (1 + 0.05)) <= 80:
        print('Barato')
    elif (pant * (1 + 0.05)) > 80 and (pant * (1 + 0.05)) <= 120:
        print('Normal')
    elif (pant * (1 + 0.05)) > 120 and (pant * (1 + 0.05)) <= 200:
        print('Caro')   
    else:
        print('Muito caro')           
elif pant > 50 and pant <= 100:
    print(pant * (1 + 0.10))
    if (pant * (1 + 0.10)) <= 80:
        print('Barato')
    elif (pant * (1 + 0.10)) > 80 and (pant * (1 + 0.10)) <= 120:
        print('Normal')
    elif (pant * (1 + 0.10)) > 120 and (pant * (1 + 0.10)) <= 200:
        print('Caro')   
    else:
        print('Muito caro')    
else:
    print(pant * (1 + 0.15))
    if (pant * (1 + 0.15)) <= 80:
        print('Barato')
    elif (pant * (1 + 0.15)) > 80 and (pant * (1 + 0.15)) <= 120:
        print('Normal')
    elif (pant * (1 + 0.15)) > 120 and (pant * (1 + 0.15)) <= 200:
        print('Caro')   
    else:
        print('Muito caro')    