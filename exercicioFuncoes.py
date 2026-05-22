# EXERCÍCIO 1
# Criar uma função que recebe o preço original
# e a porcentagem de desconto.
# Depois mostrar o novo preço com 20% de desconto.

def aplicar_desconto(preco, desconto):
    novo_preco = preco - (preco * desconto / 100)
    return novo_preco

preco_produto = float(input("Digite o preço do produto: "))
resultado = aplicar_desconto(preco_produto, 20)
print("Preço com desconto:", resultado)

# EXERCÍCIO 2
# Criar uma função que verifica se a senha
# possui pelo menos 8 caracteres.

def validar_senha(senha):
    if len(senha) < 8:
        return False

    else:
        return True

senha_usuario = input("Digite uma senha: ")
print(validar_senha(senha_usuario))

# EXERCÍCIO 3
# Criar uma função para analisar a temperatura
# de um servidor.

def analisar_resfriamento(temperatura):
    if temperatura < 15:
        return "Resfriamento Excessivo"
    elif temperatura <= 25:
        return "Temperatura Ideal"
    else:
        return "Alerta de Superaquecimento!"

temp = float(input("Digite a temperatura: "))
print(analisar_resfriamento(temp))

# EXERCÍCIO 4
# Criar uma função que calcula o custo
# de um servidor baseado nas horas de uso.

def calcular_custo_servidor(horas_uso, tipo_servidor):

    if tipo_servidor == "Basico":
        custo = horas_uso * 2
    elif tipo_servidor == "Avancado":
        custo = horas_uso * 5
    else:
        return "Tipo inválido"
    return custo

horas = int(input("Digite as horas: "))
tipo = input("Digite o tipo do servidor: ")
total = calcular_custo_servidor(horas, tipo)
print("Valor total: R$", total)

# EXERCÍCIO 5
# Verificar se o final do IP é 0 ou 255.

def verificar_ip(numero):

    if numero == 0 or numero == 255:
        return "Acesso Bloqueado (IP de Rede/Broadcast)"
    else:
        return "Acesso Liberado"

final_ip = int(input("Digite o final do IP: "))
print(verificar_ip(final_ip))

# EXERCÍCIO 6
# Verificar se a mensagem possui palavras
# suspeitas como "grátis" ou "urgente".

def verificar_spam(mensagem):

    mensagem = mensagem.lower()

    if "grátis" in mensagem or "urgente" in mensagem:
        return True

    else:
        return False

texto = input("Digite a mensagem: ")
print(verificar_spam(texto))

# EXERCÍCIO 7
# Criar uma calculadora usando funções
# e menu interativo.


def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

while True:

    print("\n1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "0":
        break

    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))

    if opcao == "1":
        print("Resultado:", somar(num1, num2))

    elif opcao == "2":
        print("Resultado:", subtrair(num1, num2))

    elif opcao == "3":
        print("Resultado:", multiplicar(num1, num2))

    elif opcao == "4":
        print("Resultado:", dividir(num1, num2))

    else:
        print("Opção inválida")

# EXERCÍCIO 8
# Criar uma função de saque que atualiza
# o saldo da conta.

def realizar_saque(saldo_atual, valor_saque):
    if valor_saque > saldo_atual:

        print("Saldo insuficiente")
        return saldo_atual

    else:
        saldo_atual = saldo_atual - valor_saque
        return saldo_atual


saldo = 1000


while True:

    print("\nSaldo atual:", saldo)

    saque = float(input("Digite o valor do saque (0 para sair): "))

    if saque == 0:
        break

    saldo = realizar_saque(saldo, saque)


# EXERCÍCIO 9
# Substituir todas as vogais por *.

def criptografar_texto(palavra):

    nova_palavra = ""

    for letra in palavra:

        if letra in "aeiouAEIOU":

            nova_palavra = nova_palavra + "*"

        else:

            nova_palavra = nova_palavra + letra

    return nova_palavra

texto = input("Digite uma palavra: ")
print(criptografar_texto(texto))

# EXERCÍCIO 10
# Criar um sistema de login com no máximo
# 3 tentativas.

def validar_usuario(usuario):

    if usuario == "admin":
        return True

    else:
        return False

def validar_senha(senha):

    if senha == "Root123":
        return True

    else:
        return False

tentativas = 3

while tentativas > 0:

    usuario = input("Digite o usuário: ")
    senha = input("Digite a senha: ")

    if validar_usuario(usuario) and validar_senha(senha):
        print("Acesso Concedido")
        break

    else:

        print("Login incorreto")
        tentativas = tentativas - 1
        print("Tentativas restantes:", tentativas)

if tentativas == 0:
    print("Sistema Bloqueado!")