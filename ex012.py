prod = float(input('Digite o valor do produto: '))
desconto = prod - (prod*5/100)

print('\n O seu produto que antes custava {:.2f}, com o desconto de 5% na promoção fica por apenas {:.2f}\n'.format(prod, desconto))