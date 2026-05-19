# 1. Separador de Dígitos (Matemática Modular)

# Escreva um programa que receba um número inteiro
# de 3 dígitos e exiba:
# - centena
# - dezena
# - unidade

numero = int(input("Digite um numero de 3 digitos: "))

centena = numero // 100
dezena = (numero // 10) % 10
unidade = numero % 10

print("Centena:", centena)
print("Dezena:", dezena)
print("Unidade:", unidade)


# 2. Validador de Aposentadoria

# O programa deve exibir True se:
# - idade >= 65
# OU
# - contribuicao >= 35

idade = int(input("Digite sua idade: "))
contribuicao = int(input("Digite o tempo de contribuicao: "))

print(idade >= 65 or contribuicao >= 35)


# 3. Cálculo de Juros Compostos

# Fórmula:
# Montante = Capital * (1 + taxa/100) ** tempo

capital = float(input("Digite o valor inicial: "))
taxa = float(input("Digite a taxa de juros mensal (%): "))
tempo = int(input("Digite o tempo em meses: "))

montante = capital * (1 + taxa / 100) ** tempo

print("O valor final do investimento sera de:", montante)


# 4. Gráfico de Barras em Texto

# O programa deve desenhar uma barra usando #
# proporcional à nota digitada.

nota = int(input("Digite uma nota de 1 a 10: "))

barra = "#" * nota

print(barra)


# 5. Ovos na Caixa

# Cada caixa comporta 12 ovos.
#
# O programa deve mostrar:
# - quantidade de caixas completas
# - quantidade de ovos restantes

quantidade_ovos = int(input("Digite a quantidade de ovos: "))

caixas = quantidade_ovos // 12
sobras = quantidade_ovos % 12

print("Quantidade de caixas completas:", caixas)
print("Quantidade de ovos restantes:", sobras)


# 6. Troca de Valores

# Receba dois valores e troque-os de posição.
#Dicas:
#Em muitas linguagens você precisaria criar uma terceira variável "temporária". No Python, você pode usar a atribuição múltipla!
#Tente usar a sintaxe avançada de operadores de atribuição: a, b = b, a.


a = input("Digite o valor de A: ")
b = input("Digite o valor de B: ")

a, b = b, a

print("Novo valor de A:", a)
print("Novo valor de B:", b)


# 7. Validador de Arquivo

#Crie um programa que receba o nome completo de um arquivo (ex: "relatorio.pdf" ou "foto.png"). O programa deve exibir True se o arquivo for um PDF e False se não for. (Sem usar if!).
#
# O programa deve exibir True se o arquivo
# for PDF e False caso contrário.

nome_arquivo = input("Digite o nome do arquivo: ").lower()

print(".pdf" in nome_arquivo)



# 8. Calculadora de IMC com Alerta Booleano

# Fórmula:
# IMC = peso / altura²
#
# O programa deve mostrar:
# - valor do IMC
# - True se estiver entre 18.5 e 24.9

peso = float(input("Digite seu peso em kg: "))
altura = float(input("Digite sua altura em metros: "))

imc = peso / (altura ** 2)

print("Seu IMC é:", imc)

print(18.5 <= imc <= 24.9)


# 9. Caixa Eletrônico Simplificado

#O usuário deseja sacar um valor múltiplo de 10. O programa deve calcular quantas notas de R$ 50,00 e quantas notas de R$ 10,00 serão entregues, priorizando as notas maiores.

# O programa deve calcular:
# - quantidade de notas de 50
# - quantidade de notas de 10

valor = int(input("Digite o valor do saque: "))

notas_50 = valor // 50

valor %= 50

notas_10 = valor // 10

print("Quantidade de notas de 50:", notas_50)
print("Quantidade de notas de 10:", notas_10)