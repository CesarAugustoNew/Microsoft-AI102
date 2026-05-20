#Exercício 1: Saudação por Turno Enunciado: Peça para o usuário digitar a hora atual (um número inteiro de 0 a 23). 
#Se a hora for menor que 12, exiba "Bom dia!". Se for entre 12 e 17 (menor que 18), exiba "Boa tarde!". Caso contrário, exiba "Boa noite!". 

hora_atual = int(input("Digite a hora atual: "))
if hora_atual < 12:
    print("Bom dia")
elif hora_atual >= 12 and hora_atual <= 17:
    print("Boa Tarde")
else:
    print("Boa noite")    

#Exercício 2: Qual é o Maior? Enunciado: Peça para o usuário digitar dois números inteiros. 
#O programa deve verificar e imprimir qual dos dois é o maior, ou se eles são iguais. 

print("Digite dois numeros inteiros")
numero_um = int(input("Digite o numero 1: "))
numero_dois = int(input("Digite o numero 2: "))

if numero_um > numero_dois:
    print("Numero um maior que numero dois")
elif numero_dois > numero_um:
    print("Numero dois maior que numero um")
else:
    print("O numero um e numero dois são iguais")

#Exercício 3: Aprovação com Faltas Enunciado: Para um aluno ser aprovado, ele precisa ter média maior ou igual a 7.0 E ter menos de 10 faltas. 
#Peça para o usuário digitar a média e a quantidade de faltas. Se ele cumprir as duas regras, mostre "Aprovado". Se não, mostre "Reprovado". 
#(Dica: Use a palavra and para juntar as condições no if). 

media = float(input("Digite a sua media: "))
faltas = int(input("Digite a quantidade de faltas: "))

if media >= 7 and faltas < 10:
    print("O aluno esta aprovado")
else:
    print("Aluno reprovado")

#Exercício 4: Permissão da Montanha-Russa Enunciado: Uma montanha-russa exige que a pessoa tenha pelo menos 1.50m de altura para ir sozinha. 
#Se tiver entre 1.20m e 1.49m, só pode ir acompanhada. Abaixo de 1.20m, não pode ir. Peça a altura da pessoa em metros e diga a regra aplicável.

altura = float(input("Digite a sua altura: "))
if altura >= 1.5:
    print("Pode ir sozinho no brinquedo")
elif altura >= 1.20 and altura <= 1.49:
    print("Pode ir no brinquedo acompanhado")
elif altura < 1.20:
    print("Não pode ir no brinquedo")
else:
    print("Altura invalida")

#Exercício 5: Calculadora Básica Enunciado: Peça dois números ao usuário. Depois, pergunte qual operação ele deseja realizar: digite "1" para somar ou "2" para subtrair.
#Faça a operação escolhida e mostre o resultado. Se ele digitar outra coisa, mostre "Operação inválida".  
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

#Exercício 6: Categoria de Idade Esportiva Enunciado: Peça a idade de um atleta e mostre sua categoria:
#Até 12 anos: Infantil
#De 13 a 17 anos: Juvenil
#18 anos ou mais: Adulto

idade = int(input("Digite a sua idade para saber sua categoria: "))
if idade >= 12:
    print("Categoria Infantil")
elif idade >= 13 and idade <= 17:
    print("Categoria Juvenil")
elif idade > 18:
    print("Categoria Adulto")
else:
    print("Opção invalida")

#Exercício 7: Ano Bissexto Enunciado: Peça para o usuário digitar um ano (ex: 2024). 
#Para um ano ser bissexto, ele deve ser divisível por 4. (Simplificação do cálculo real para iniciantes). 
#Se for bissexto, imprima "O ano tem 366 dias". Senão, "O ano tem 365 dias". 

ano = int(input("Digite um ano: "))
if ano % 4 == 0:
    print("Esse ano e bissexto")
else:
    print("Esse ano não e bissexto")


#Exercício 8: Lógica de Troco do Supermercado Enunciado: Peça para o usuário o valor total da compra e qual o valor que ele entregou em dinheiro para pagar. 
#Se o dinheiro for menor que a compra, mostre "Falta dinheiro! Faltam R$ [valor]". Se for exato, mostre "Pagamento exato, não há troco.". 
#Se for maior, calcule o troco e mostre "Pagamento aprovado. Seu troco é de R$ [valor]".

valor_compra = float(input("Digite o valor da sua compra: "))
valor_pago = float(input("Digite o valor entregue"))

if valor_compra > valor_pago:
    falta = valor_compra - valor_pago
    print(f"Falta pagar {falta}")
elif valor_compra == valor_pago:
    print("Pagamento exato, não há troco")
elif valor_compra < valor_pago:
    troco = valor_compra - valor_pago
    print(f"Pagamento aprovado, Seu troco é de {troco}")
else:
    print("Valor invalido")

#Exercício 9: Caixa Eletrônico (Notas Múltiplas) Enunciado: Um caixa eletrônico só possui notas de R$ 10,00. 
#Peça para o usuário digitar o valor que deseja sacar. O programa deve verificar se o valor é válido (ou seja, se é múltiplo de 10). 
#Se for, exiba "Saque autorizado". Senão, exiba "Valor inválido. O caixa só opera com notas de R$ 10". 

print("Caixa somento com notas de 10")
saque = float("Digite o valor a ser sacado")

if saque % 10 == 0:
    print("Saque autorizado")
else:
    print("Saque não autorizado")


#Exercício 10: Triângulo Válido Enunciado: Peça três números inteiros que representam os três lados de um triângulo. 
#Para que o triângulo exista, a soma de dois lados quaisquer deve ser sempre MAIOR que o terceiro lado. 
#Verifique se as medidas formam um triângulo. 

print("Digite os três lados para verificar se um triângulo existe")
lado_um = int(input("Digite o primeiro lado"))
lado_dois = int(input("Digite o segundo lado"))
lado_tres = int(input("Digite o terceiro lado"))

if lado_um + lado_dois > lado_tres:
    print("O triângulo existe")
else:
    print("O triângulo não existe")

#Exercício 11: Classificador de Triângulos Enunciado: (Continuação da lógica anterior). Peça três lados de um triângulo. 
#Se os três lados forem iguais, imprima "Triângulo Equilátero". Se apenas dois lados forem iguais, imprima "Triângulo Isósceles". 
#Se todos forem diferentes, imprima "Triângulo Escaleno". 

print("Digite três lados de um Triângulo")
um_lado = int(input("Digite o primeiro lado: "))
dois_lado = int(input("Digite o segundo lado: "))
tres_lado = int(input("Digite o terceiro lado: "))

if um_lado == dois_lado == tres_lado:
    print("Triângulo Equilátero")
elif um_lado == dois_lado or dois_lado == tres_lado:
    print("Triângulo Isósceles")
else:
    print("Triângulo Escaleno")

#Exercício 12: Dano em Jogo de RPG Enunciado: Peça o "Poder de Ataque" do jogador e a "Defesa" do monstro. 
#O dano causado é o Ataque menos a Defesa. Porém, o dano nunca pode ser negativo (se a defesa for maior que o ataque, o dano é zero). 
#Calcule o dano real e exiba: "O monstro sofreu X de dano!". 
poder_de_ataque = int(input("Digite o poder de ataque: "))
defesa_do_monstro = int(input("Digite a defesa do monstro: "))
dano_causado = poder_de_ataque - defesa_do_monstro

if poder_de_ataque < 0:
    print("Poder de atque invalido")
elif defesa_do_monstro > poder_de_ataque:
    print("O monstro não sofreu dano")
elif poder_de_ataque > defesa_do_monstro:
    print(f"O monstro sofreu de dano {poder_de_ataque}")

#Exercício 13: Doação de Sangue Enunciado: Para doar sangue, a pessoa precisa ter entre 16 e 69 anos e pesar mais de 50 kg. Peça a idade e o peso do usuário. 
#Se ele atender a ambos os critérios, exiba "Apto para doação". Caso contrário, informe "Não apto para doação".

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

#Exercício 14: Calculadora de Imposto de Renda Enunciado: Peça o salário do usuário.
#Se for até R$ 2.000,00: "Isento de Imposto"
#Se for entre R$ 2.000,01 e R$ 5.000,00: O imposto é de 10% sobre o salário.
#Acima de R$ 5.000,00: O imposto é de 20% sobre o salário. Calcule e mostre o valor do imposto.

salario_atual = float(input("Digite seu salario atual: "))
if salario_atual < 2000.0:
    print("Isento de imposto")
elif salario_atual >= 2001.0 and salario_atual < 5000.0:
    imposto = salario_atual * 0.10
    salario_novo = salario_atual - imposto
    print(f"Seu salario com o desconto do imposto é de: {salario_novo}")
elif salario_atual >= 5000.0:
    imposto = salario_atual * 0.20
    salario_novo = salario_atual - imposto
    print(f"Seu salario com o desconto do imposto é de: {salario_novo}")




