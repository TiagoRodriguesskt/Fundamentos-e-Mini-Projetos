'''
Docstring for fundamnentos
This module covers the basics of Python programming.
Números inteiros, reais, complexos, booleanos, strings, listas, tuplas, conjuntos, dicionários, 
variáveis, entrada de dados, conversão de tipos, condicionais, laços de repetição, funções.

'''

#COMO CRIAR E USAR VARIAVEIS;
nome = 'Tiago'
msg = 'Ola ' + nome + '!'
print(msg)

# COMO RECEBER DADOS DO USUARIO;
idade = input('Qual sua idade? ')
print('Minha idade é ' + idade + ' anos!')

# CONVERSÃO DE NÚMEROS;
ano_nascimento = input('Em que ano você nasceu? ')
idade = 2026 - int(ano_nascimento)
print('Sua idade é ' + str(idade) + ' anos!')

# COMO USAR STRINGS;
frase = 'Python é uma linguagem de programação incrível!'
print(frase.upper()) # CONVERTE PARA MAIÚSCULAS
print(frase.lower()) # CONVERTE PARA MINÚSCULAS
print(frase.title()) # CONVERTE A PRIMEIRA LETRA DE CADA PALAVRA PARA MAIÚSCULA
print(frase.replace('Python', 'C#')) # SUBSTITUI O VALOR DE UMA STRING POR OUTRO
print(frase.split()) # DIVIDE A STRING EM UMA LISTA DE PALAVRAS
print(frase.find('linguagem')) # RETORNA A POSIÇÃO INICIAL DA PALAVRA NA STRING
print(len(frase)) # RETORNA O TAMANHO DA STRING
print(frase.strip()) # RETORNA A STRING SEM OS ESPAÇOS EM BRANCO NO INÍCIO E FIM

# COMO CRIAR E USAR CONDICIONAIS;
numero = int(input('Digite um número: '))
if numero % 2 == 0:
    print('O número é par.')
else:
    print('O número é ímpar.')

estou_livre = input('Você está livre hoje? (sim/não) ').lower() == 'sim'
if estou_livre == 'sim': 
    print('Estou indo aí!')
else:
    print('Estou ocupado.')

# LAÇOS DE REPETIÇÃO FOR;
for item in range(5): # 0 a 4
    print(f'Produto {item}')


# LAÇOS DE REPETIÇÃO WHILE;
tentativas = 3
while tentativas < 0:
    print('Tentativa inválida!')
    tentativas = tentativas + 1
print('Número de tentativas esgotadas!')

senha = ''
while senha != 'python123':
    senha = input('Digite a senha correta: ')
print('Senha correta! Acesso concedido.')


# COMO LIDAR COM COLEÇÕES E LISTAS;
# listas(manipular)
nomes = ['Tiago', 'João', 'Maria']
print(nomes)
print(nomes[0]) # Primeiro item da lista
print(nomes[-1]) # Último item da lista
nomes.append('Ana') # Adiciona um item ao final da lista
print(nomes)
nomes.remove('João') # Remove um item da lista
print(nomes)
nomes.insert(0, 'João') # Insere um item na posição especificada
print(nomes)

for nome in nomes:
    print(f'Ola, {nome}!')

idade = [12, 15, 18, 25, 30, 22, 28]
for i in idade: # Verifica se a idade é maior ou igual a 18
    if i >= 18:
        print(f'Idade {i}: Pode entrar!')
    else:
        print(f'Idade {i}: Entrada proibida!')
 
#coloçõpes - tuplas
cores = ('vermelho, verde, azul')
print(cores)
print(cores[1]) # Acessa o segundo item da tupla
print(cores[0:2]) # Acessa os dois primeiros itens da tupla
print(cores[-1]) # Acessa o ultimo item da tupla
# coloçõpes - dicionários
pessoa = {'nome': 'Tiago', 'idade': 25, 'cidade': 'São Paulo'}
print(pessoa)
print(pessoa['nome']) # Acessa o valor da chave 'nome'
print(pessoa['idade']) # Acessa o valor da chave 'idade'
print(pessoa['cidade']) # Acessa o valor da chave 'cidade'
pessoa['idade'] = 26 # Atualiza o valor da chave 'idade'
print(pessoa)




# PROBLEMA 1 - VALOR POR HORA;
'''
Escreva um programa que retorne o valor por hora de um funcionário,
com base no seu salário mensal e na quantidade de horas trabalhadas por mês.
''' 
salario_mensal = float(input('Digite seu salário mensal: R$ '))
horas_trabalhadas = float(input('Digite a quantidade de horas trabalhadas por mês:'))

valor_hora = float(salario_mensal) / int(horas_trabalhadas)
print(f'Seu valor por hora é: R$ {valor_hora:.2f}')



#PROBLEMA 2 - QUAL Ó NUMERO MAIOR?
'''
Escreva um programa que receba dois valores e 
exibe qual é o maior deles.
'''
num1 = int(input('Digite o primeiro número: '))
num2 = int(input('Digite o segundo número: '))

if num1 > num2:
    print('O primeiro número é maior.')
else:
    print('O segundo número é maior.')



# PROBLEMA 3 - VALIDADOR DE SENHA;
'''
Você travalha em sistema que precisa que todas as senhas digitadas por usuários são validas
Para uma senha ser válida, ela deve ter pelo menos 6 carcteres.
'''
senha = input('Digite sua senha: ')
if len(senha) >= 6:
    print('Senha válida!')
else:
    print('Senha inválida! A senha deve ter pelo menos 6 caracteres.')



# PROBLEM 4 - GERENCIADOR DE LOGIN SIMPLES;
'''
Crie um gerenciador de login simples, com máximo de 3 tentativas.
(Teremos apenas um único usuário e senha permitidos.)

usuário_permitido = 'admin'
senha_permitida = 'python123'

Após 3 tentativas falhas, se o usuário estiver errado exibir:
"Aguarde 30 minutos para tentar novamente."
Se o usuário acertar usuario e senha antes das 3 tentativas, exibir:
"Login realizado com sucesso!"
'''
usuario_permitido = 'admin'
senha_permitida = 'python123'
tentaivas = 0

while tentaivas < 3:
    usuario = input('Digite o usuario: ')
    senha = input('Digite a senha: ')

    if usuario == usuario_permitido and senha == senha_permitida:
        print('Logiin realizado com sucesso!')
    else:
        print('Usuário ou senha incorretos. Tente novamente.')
        tentaivas += 1
        if tentaivas == 3:
            print('Aguarde 30 minutos para tentar novamente.')
        
    
# PROBLEMA 5 - GASTO TOTAIS DE COM PAGAMENTOS DE SALÁRIO;
'''
DADO UMA LISTA DE SALÁRIOS, CALCULE O TATAL PAGO A TODOS OS FUNCIONÁRIOS
'''
salarios = [2500.00, 3200.50, 1800.75, 4000.00, 1500.25]
total_pago = 0.0

for salario in salarios:
    total_pago += salario

print(f'Total pago a todos os funcionários: R$ {total_pago:.2f}')


