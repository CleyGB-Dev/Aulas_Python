salario = float(input('Digite seu salário: R$ '))
reajuste = salario + (salario * 15 / 100)

print('\n O antigo salário de R$ {:.2f}, será reajustado com o aumento de 15%, e irá ficar em: {:.2f}\n'.format(salario,reajuste))