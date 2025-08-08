#carro 60 reais o dia e 0.15 por km rodado
km = float(input('Quantos KM o carro percorrereu? '))
dia = int(input('Por quantos dias este carro esteve alugado?'))
diaria = dia * 60
km_rodado = km * 0.15
total = diaria + km_rodado

print('\n Você passou {} dias com o veículo, totalizando uma diária de: {:.2f} Reais'.format(dia, diaria))
print('\n Você percorreu uma distância de {:.2f} km, isto totaliza um total de {:.2f} Reais'.format(km, km_rodado))
print('\n A soma dos custos gera um total a pagar de: {:.2f} Reais\n'.format(total))