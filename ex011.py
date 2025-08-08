altura = float(input('Digite a altura da parede: '))
largura = float(input('Digite a largura da parede: '))
area = altura * largura
tinta = area / 2

print('\n O tamanho da parede é de: {:.2f} x {:.2f}\n A área é de {:.2f} m²\n A quantidade de tinta necessária para pintar esta parede é de: {:.2f} litros\n'.format(altura,largura,area,tinta))
