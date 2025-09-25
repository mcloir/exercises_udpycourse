preço = float(input('Insira o preço de venda para simulação de pagamento:'))
avista = preço - 0.1 * preço
parcelado = preço / 3
comissao = avista * 0.05
print(f'Formas de pagamento:')
print(f'À vista: R${avista.__round__(2)}')
print(f'Parcelamento: 3 x R$ {parcelado.__round__(2)}')
print(f'Comissão sobre preço à vista de 5%: R$ {comissao.__round__(2)}')