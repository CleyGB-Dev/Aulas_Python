from random import randint

print('\n Bem vindo a Roleta Russa da Ortop!')

srt = randint(1,6)

num = int(input("\nTeste sua sorte, digite um núemero de 1 a 6: \n"))

if num > 6:
    print('Número inválido!')

elif num == srt:
    print('\n BANG!! Você morreu!')


elif num != srt:
    print('\n Você é gay!')
