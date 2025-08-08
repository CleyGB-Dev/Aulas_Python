import random

nomes = []

for i in range(4):
    nome = input(f'Digite o {i+1}º nome: ')
    nomes.append(nome)  # Adiciona o nome à lista

random.shuffle(nomes)  # Embaralha a lista

print('Lista de nomes em ordem aleatória:')
for nome in nomes:
    print(nome)
