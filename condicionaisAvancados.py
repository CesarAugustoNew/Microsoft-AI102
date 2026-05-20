# Exercício 1: Saudação por Turno

hora_atual = int(input("Digite a hora atual: "))

if hora_atual < 12:
    print("Bom dia")
elif hora_atual >= 12 and hora_atual <= 17:
    print("Boa Tarde")
else:
    print("Boa noite")

# Exercício 2: Qual é o Maior?

print("Digite dois numeros inteiros")

numero_um = int(input("Digite o numero 1: "))
numero_dois = int(input("Digite o numero 2: "))

if numero_um > numero_dois:
    print("Numero um maior que numero dois")
elif numero_dois > numero_um:
    print("Numero dois maior que numero um")
else:
    print("O numero um e numero dois são iguais")


# Exercício 3: Aprovação com Faltas

media = float(input("Digite a sua media: "))
faltas = int(input("Digite a quantidade de faltas: "))

if media >= 7 and faltas < 10:
    print("O aluno esta aprovado")
else:
    print("Aluno reprovado")


# Exercício 4: Permissão da Montanha-Russa

altura = float(input("Digite a sua altura: "))

if altura >= 1.5:
    print("Pode ir sozinho no brinquedo")
elif altura >= 1.20 and altura <= 1.49:
    print("Pode ir no brinquedo acompanhado")
elif altura < 1.20:
    print("Não pode ir no brinquedo")
else:
    print("Altura invalida")


# Exercício 5: Calculadora Básica

print("Digite dois numeros")

nunu = int(input("Digite o primeiro numero: "))
nunu_dois = int(input("Digite o segundo numero: "))

opcao = int(input("Digite 1 para soma ou 2 para subtração: "))

if opcao == 1:
    resultado = nunu + nunu_dois
    print(f"A soma do numero um com numero dois é de: {resultado}")

elif opcao == 2:
    resultado = nunu - nunu_dois
    print(f"A subtração do numero um com numero dois é de: {resultado}")

else:
    print("Opção invalida")


# Exercício 6: Categoria de Idade Esportiva

idade = int(input("Digite a sua idade para saber sua categoria: "))

if idade <= 12:
    print("Categoria Infantil")

elif idade >= 13 and idade <= 17:
    print("Categoria Juvenil")

elif idade >= 18:
    print("Categoria Adulto")

else:
    print("Opção invalida")


# Exercício 7: Ano Bissexto

ano = int(input("Digite um ano: "))

if ano % 4 == 0:
    print("Esse ano e bissexto")
else:
    print("Esse ano não e bissexto")


# Exercício 8: Lógica de Troco do Supermercado

valor_compra = float(input("Digite o valor da sua compra: "))
valor_pago = float(input("Digite o valor entregue: "))

if valor_compra > valor_pago:
    falta = valor_compra - valor_pago
    print(f"Falta pagar {falta}")

elif valor_compra == valor_pago:
    print("Pagamento exato, não há troco")

elif valor_pago > valor_compra:
    troco = valor_pago - valor_compra
    print(f"Pagamento aprovado, Seu troco é de {troco}")

else:
    print("Valor invalido")

# Exercício 9: Caixa Eletrônico

print("Caixa somente com notas de 10")

saque = float(input("Digite o valor a ser sacado: "))

if saque % 10 == 0:
    print("Saque autorizado")
else:
    print("Saque não autorizado")

# Exercício 10: Triângulo Válido

print("Digite os três lados para verificar se um triângulo existe")

lado_um = int(input("Digite o primeiro lado: "))
lado_dois = int(input("Digite o segundo lado: "))
lado_tres = int(input("Digite o terceiro lado: "))

if (
    lado_um + lado_dois > lado_tres and
    lado_um + lado_tres > lado_dois and
    lado_dois + lado_tres > lado_um
):
    print("O triângulo existe")
else:
    print("O triângulo não existe")

# Exercício 11: Classificador de Triângulos

print("Digite três lados de um Triângulo")

um_lado = int(input("Digite o primeiro lado: "))
dois_lado = int(input("Digite o segundo lado: "))
tres_lado = int(input("Digite o terceiro lado: "))

if um_lado == dois_lado == tres_lado:
    print("Triângulo Equilátero")

elif (
    um_lado == dois_lado or
    dois_lado == tres_lado or
    um_lado == tres_lado
):
    print("Triângulo Isósceles")

else:
    print("Triângulo Escaleno")

# Exercício 12: Dano em Jogo de RPG

poder_de_ataque = int(input("Digite o poder de ataque: "))
defesa_do_monstro = int(input("Digite a defesa do monstro: "))

dano_causado = poder_de_ataque - defesa_do_monstro

if poder_de_ataque < 0:
    print("Poder de ataque invalido")

elif defesa_do_monstro > poder_de_ataque:
    print("O monstro não sofreu dano")

else:
    print(f"O monstro sofreu {dano_causado} de dano!")

# Exercício 13: Doação de Sangue

doador_idade = int(input("Digite sua idade: "))
peso_doador = float(input("Digite seu peso: "))

if doador_idade >= 16 and doador_idade <= 69:
    idade_valida = True
else:
    idade_valida = False

if idade_valida and peso_doador > 50.0:
    print("Doador apto")
else:
    print("Não pode doar sangue")


# Exercício 14: Calculadora de Imposto de Renda

salario_atual = float(input("Digite seu salario atual: "))

if salario_atual <= 2000.0:
    print("Isento de imposto")

elif salario_atual >= 2000.01 and salario_atual <= 5000.0:
    imposto = salario_atual * 0.10
    salario_novo = salario_atual - imposto

    print(f"Seu salario com o desconto do imposto é de: {salario_novo}")

elif salario_atual > 5000.0:
    imposto = salario_atual * 0.20
    salario_novo = salario_atual - imposto

    print(f"Seu salario com o desconto do imposto é de: {salario_novo}")
