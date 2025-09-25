seg = int(input('Digite o total de segundos:'))

m = int(seg % 3600 / 60) # resto da divisão - total de minutos
h = int(seg / 3600)
s = seg - h * 3600 - m * 60 #total de seguntos
print(f"""o resultado é de {h}h {m}' {s}"!!!!""") #este teu um trabalho da porra...