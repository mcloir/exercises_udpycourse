h = int(input('Insira hora:'))
m = int(input('Insira minutos:'))
s = int(input('Insira segundos:'))
dur = int(input('Insira duração em segundos:'))

durtotal = h * 3600 + m * 60 + s + dur # duração total em segundos

m = int(durtotal % 3600 / 60) # resto da divisão - total de minutos
h = int(durtotal / 3600)
s = durtotal - h * 3600 - m * 60 #total de seguntos
print(f"""A duração total para o experimento será de {h}h {m}' {s}"!!!!""") #este teu um trabalho da porra...