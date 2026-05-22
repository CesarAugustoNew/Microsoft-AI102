# Exercício 1
# Criando uma função chamada saudacao
# Ela recebe um nome como parâmetro
# e mostra uma mensagem de boas-vindas

def saudacao(nome):
    print("Olá,", nome + "! Seja bem-vindo(a) ao sistema.")

# Chamando a função e passando um nome
saudacao("João")

# Exercício 2
# Criando uma função chamada calcular_dobro
# Ela recebe um número e retorna o dobro dele

def calcular_dobro(numero):
    return numero * 2

# Pedindo um número ao usuário
num = int(input("Digite um número: "))

# Chamando a função e guardando o resultado
resultado = calcular_dobro(num)

# Mostrando o resultado na tela
print("O dobro é:", resultado)

# Exercício 3
# Criando uma função chamada e_par
# Ela verifica se o número é par ou ímpar

def e_par(numero):
    
    # Se o resto da divisão por 2 for igual a 0
    # o número é par
    if numero % 2 == 0:
        return "Par"
    
    # Caso contrário, é ímpar
    else:
        return "Ímpar"

# Pedindo um número ao usuário
num = int(input("Digite um número inteiro: "))

# Mostrando o resultado
print(e_par(num))

# Exercício 4
# Criando uma função chamada calcular_area
# Ela recebe base e altura
# e retorna a área do retângulo

def calcular_area(base, altura):
    return base * altura

# Pedindo os valores ao usuário
base = float(input("Digite a base: "))
altura = float(input("Digite a altura: "))

# Chamando a função
area = calcular_area(base, altura)

# Mostrando o resultado
print("A área do retângulo é:", area)   

# Exercício 5
# Criando uma função chamada gerar_email
# Ela recebe um nome e cria um e-mail corporativo

def gerar_email(nome):
    return nome + "@empresa.com"

# Pedindo o nome do funcionário
nome = input("Digite o nome do funcionário: ")

# Chamando a função
email = gerar_email(nome)

# Mostrando o e-mail gerado
print("E-mail gerado:", email)