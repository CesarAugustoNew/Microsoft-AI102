# 1. Soma de Dois Números

# Escreva um programa que exiba a soma de dois números.
#
# Dicas:
# - Utilize o operador de atribuição =
# - Utilize o operador de soma +
# - Utilize a função de exibição print()

numero1 = 10
numero2 = 5

soma = numero1 + numero2

print("A soma dos numeros é igual a:", soma)


# 2. Conta do Restaurante (Divisão Justa)

# Escreva um programa que receba o valor total da conta
# de um restaurante e o número de amigos que vão dividir
# o pagamento.
#
# O programa deve:
# - calcular uma gorjeta fixa de 10%
# - somar ao valor total
# - mostrar quanto cada amigo deve pagar

valor_conta = float(input("Digite o valor da conta: "))
numero_amigos = int(input("Digite o numero de amigos: "))

valor_gorjeta = 0.10 * valor_conta
valor_total = valor_conta + valor_gorjeta
valor_por_pessoa = valor_total / numero_amigos

print("O valor que cada amigo ira pagar é de:", valor_por_pessoa)


# 3. Conversor de Temperatura

# Converta uma temperatura de Celsius para Fahrenheit.
#
# Fórmula:
# F = C * 1.8 + 32

celsius = float(input("Digite a temperatura em Celsius: "))

temperatura_em_fahrenheit = celsius * 1.8 + 32

print("A temperatura em Fahrenheit é de:", temperatura_em_fahrenheit)


# 4. Calculadora de Área de Retângulo

# Receba a base e a altura de um retângulo e mostre a área.
#
# Fórmula:
# Área = base * altura

base = float(input("Digite a base: "))
altura = float(input("Digite a altura: "))

area = base * altura

print("A area é igual a:", area)


# 5. Conversor de Tempo (Minutos para Horas)

# Crie um programa que receba um tempo total em minutos
# e transforme em horas e minutos.
#
# Exemplo:
# 135 minutos = 2 horas e 15 minutos

tempo_minutos = int(input("Digite o tempo em minutos: "))

valor_horas = tempo_minutos // 60
valor_minuto = tempo_minutos % 60

print("Agora são:", valor_horas, "hora(s) e", valor_minuto, "minuto(s)")


# 6. Calculadora de Média Simples

# Receba três notas de um aluno,
# calcule e exiba a média final.
#
# Fórmula:
# Média = (Nota1 + Nota2 + Nota3) / 3

nota1 = float(input("Digite o valor da primeira nota: "))
nota2 = float(input("Digite o valor da segunda nota: "))
nota3 = float(input("Digite o valor da terceira nota: "))

media = (nota1 + nota2 + nota3) / 3

print("A media do aluno é de:", media)


# 7. Calculadora de Idade

# Receba o ano de nascimento de uma pessoa
# e o ano atual.
#
# Fórmula:
# Idade = Ano Atual - Ano de Nascimento

ano_nascimento = int(input("Digite o ano do seu nascimento: "))

ano_atual = 2026

idade_pessoa = ano_atual - ano_nascimento

print("Voce tem ou tera:", idade_pessoa, "anos")


# 8. Calculadora de Salário com Desconto

# O programa deve:
# - receber o valor ganho por hora
# - receber a quantidade de horas trabalhadas
# - calcular o salário bruto
# - calcular desconto de 8%
# - mostrar o salário líquido

salario_hora = float(input("Digite quanto voce ganha por hora: "))
horas_trabalho = int(input("Digite suas horas trabalhadas: "))

salario_sem_desconto = horas_trabalho * salario_hora

desconto = salario_sem_desconto * 0.08

salario_final = salario_sem_desconto - desconto

print("Salario bruto:", salario_sem_desconto)
print("Desconto:", desconto)
print("Salario final:", salario_final)


# 9. Consumo de Combustível da Frota

# O programa deve:
# - pedir a distância da viagem
# - pedir o consumo do carro (km por litro)
# - pedir o valor da gasolina
#
# O programa deve calcular:
# - quantos litros serão necessários
# - o custo total da viagem

distancia = float(input("Digite a distancia da viagem em km: "))
carro_km = float(input("Quantos km o carro faz por litro: "))
valor_gasolina = float(input("Digite o valor da gasolina: "))

consumo_de_gasolina = distancia / carro_km

valor_gasto_gasolina = valor_gasolina * consumo_de_gasolina

print("Quantidade de litros necessarios:", consumo_de_gasolina)
print("O valor gasto em gasolina sera de:", valor_gasto_gasolina)


# 10. Calculadora de Desconto

# Receba o preço de um produto e aplique
# um desconto fixo de 10%.
#
# Fórmulas:
# Valor do Desconto = Preço * 0.10
# Preço Final = Preço - Valor do Desconto

valor_produto = float(input("Digite o valor do produto: "))

desconto = valor_produto * 0.10

valor_final = valor_produto - desconto

print("O valor do desconto é de:", desconto)
print("O valor final a ser pago sera de:", valor_final)