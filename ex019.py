from random import randint

sorteio = randint(1,4)

nome1 = input('Digite o nome do primeiro aluno: ')
nome2 = input('Digite o nome do segundo aluno: ')
nome3 = input('Digite o nome do terceiro aluno: ')
nome4 = input('Digite o nome do quarto aluno: ')

if sorteio == 1:
    print('O aluno sorteado foi: {}'.format(nome1))

elif sorteio == 2:
    print('O aluno sorteado foi: {}'.format(nome2))

elif sorteio == 3:
    print('O aluno sorteado foi: {}'.format(nome3))

elif sorteio == 4:
    print('O aluno sorteado foi: {}'.format(nome4))

else:
    print('Condição inválida!')