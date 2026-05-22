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

num = int(input("Digite um número: "))
resultado = calcular_dobro(num)
print("O dobro é:", resultado)

# Exercício 3
# Criando uma função chamada e_par
# Ela verifica se o número é par ou ímpar

def e_par(numero):

    if numero % 2 == 0:
        return "Par"
    else:
        return "Ímpar"

num = int(input("Digite um número inteiro: "))
print(e_par(num))

# Exercício 4
# Criando uma função chamada calcular_area
# Ela recebe base e altura
# e retorna a área do retângulo

def calcular_area(base, altura):
    return base * altura

base = float(input("Digite a base: "))
altura = float(input("Digite a altura: "))
area = calcular_area(base, altura)
print("A área do retângulo é:", area)   

# Exercício 5
# Criando uma função chamada gerar_email
# Ela recebe um nome e cria um e-mail corporativo

def gerar_email(nome):
    return nome + "@empresa.com"

nome = input("Digite o nome do funcionário: ")
email = gerar_email(nome)
print("E-mail gerado:", email)