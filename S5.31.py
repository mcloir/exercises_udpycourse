alt = float(input('Insira a altura em metros: '))
pes = float(input('Insira o peso em quilo: '))

if alt <= 1.2:
    if pes <= 60:
        print('Classificação A')
    elif pes > 60 and pes <= 90:
        print('Classificação D')
    else:
        print('Classificação G')
elif alt > 1.2 and alt <= 1.70:
    if pes <= 60:
        print('Classificação B')
    elif pes > 60 and pes <= 90:
        print('Classificação E')
    else:
        print('Classificação H')
else:
    if pes <= 60:
        print('Classificação C')
    elif pes > 60 and pes <= 90:
        print('Classificação F')
    else:
        print('Classificação I')