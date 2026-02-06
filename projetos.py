import random

# MINIS PROJETOS 
'''
Docstring for projetos
Mini projetos para praticar o conhecimento de Python
'''



# PROJETO 0 - CALCULADORA;
n1 = float(input('Digite o primeiro número: '))
n2 = float(input('Digite o segundo número: '))

soma = n1 + n2
subtracao = n1 - n2
multiplicacao = n1 * n2
divisao = n1 / n2

print(f'Soma: {soma}')
print(f'Subtração: {subtracao}')
print(f'Multiplicação: {multiplicacao}')
print(f'Divisão: {divisao}')



# PROJETO 1 - FATORIAL DE UM NUMERO;
#5! = 5 x 4 x 3 x 2 x 1 = 120
num =(int(input('Digite um número para calcular o fatorial: ')))

if num > 0 and type (num) == int:  # noqa: E721
    fatoral = 1
    for i in range(1, num + 1):
        print(fatoral, 'x', i, '=', fatoral * i)
        fatoral *= i
    print(f'Fatorial de {num}!= {fatoral}')
else:
    print('Digite um número inteiro positivo!')



# PROJETO 2 - CHUTE O NÚMERO;
n3 = int(input('Digite o número para acerta, entre 1 - 10: '))

while n3 != 10:
    print('Tente novamente!')
    n3 = int(input('Digite um número: '))

print('Parabéns, vocé acertou o número!')



# PROJETO 3 - MEDIDO DE  VELOCIDADE;
medido_velocidade = float(input('Digite a velocidade do carro: '))

if medido_velocidade > 80:
    print('Multado! Vocé excedeu o limite de 80km/h')
    multa = (medido_velocidade - 80) * 7
    print(f'Vocé deve pagar uma multa de R$ {multa}')
else:
    print('Vocé esta dentro do limite de velocidade!')


# PROJETO 4 - JOGO DA FORCA;
palavra_secreta = ['python', 'programação', 'computador']
escolher_palavra = random.choice(palavra_secreta)

print('Bem vindo ao jogo da forca!')

palavra = []
for i in range(len(escolher_palavra)):
    palavra.append('_')

print(' '.join(palavra))

tentativas = 0

while True:
    letra = input('Digite uma letra: ').lower()

    if letra in escolher_palavra:
        for i in range(len(escolher_palavra)):
            if escolher_palavra[i] == letra:
                palavra[i] = letra
    else:
        tentativas += 1

    print(' '.join(palavra))

    if ''.join(palavra) == escolher_palavra:
        print('Parabéns, vocé ganhou!')
        break

    if tentativas == 12:
        print('Vocé perdeu!')
        break

# PROJETO 5 - GERADOR DE SENHAS;
print('Bem vindo ao gerador de senhas! Não tem caracteres especiais!')
senha = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 
         'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 
         '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

tamanho_senha = int(input('Digite o tamanho da senha: '))
senha_gerada = []

for i in range(tamanho_senha):
    senha_gerada.append(random.choice(senha))

print(''.join(senha_gerada))

#fazendo teste!

# PROJETO 6 - CONVERSOR DE MOEDAS;
# PROJETO 7 - LISTA DE TAREFAS;
# PROJETO 8 - CONTADOR DE PALAVRAS;
# PROJETO 9 - JOGO DA VELHA;
# PROJETO 10 - SIMULADOR DE DADOS.