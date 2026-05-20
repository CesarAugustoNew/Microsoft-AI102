#Exercício 1: Positivo ou Negativo Enunciado: Crie uma variável chamada numero e atribua um valor a ela (ex: 5 ou -3). 
#Faça um programa que verifique se o número é maior ou igual a zero. Se for, imprima 
#"Número positivo". Caso contrário, imprima "Número negativo". 

numero = int(input("Digite um numero para verificar se é positivo ou negativo: "))

if numero >= 0:
    print("Numero positivo")
elif numero < 0:
    print("Numero negativo")    
else:
    print("Opção invalida")

#Exercício 2: Par ou Ímpar (O Clássico) Enunciado: Crie uma variável valor = 8. Use o operador de resto da divisão (%) 
#para verificar se o número é par (ou seja, se o resto da divisão por 2 é igual a zero). 
#Se for, mostre "É par". Senão, mostre "É ímpar" 

numero_dois = int(input("Digite um valor para verificar se é par ou impar: "))
if numero_dois % 2 == 0:
    print("Numero par")
else:
    print("Numero impar")

#Exercício 3: Pode ou não pode votar? Enunciado: Crie uma variável idade = 15. Se a idade for maior ou igual a 16, exiba 
#"Você já pode votar!". Caso contrário, exiba "Você ainda não pode votar."

idade = int(input("Digite a sua idade: "))
if idade >= 16:
    print("Voce ja pode votar")
else:
    print("Voce não pode votar")

#Exercício 4: Alerta de Temperatura Enunciado: Crie uma variável temperatura = 35. 
#Se a temperatura for maior que 30, imprima "Está muito quente, beba água!". Senão, imprima "A temperatura está agradável.".

temperatura = int(input("Digite a temperatura atual: "))
if temperatura >= 30:
    print("beba água")
else:
    print("Temperatura está agradável")

#Exercício 5: Frete Grátis Enunciado: Uma loja dá frete grátis para compras acima de R$ 150,00. 
#Crie uma variável valor_compra = 160.0. Se o valor for maior ou igual a 150, exiba 
#"Parabéns! Você ganhou frete grátis.". Caso contrário, exiba "O frete será cobrado.". 

valor_compra = float(input("Digite o valor da compra: "))
if valor_compra >= 150:
    print("Parabens! Você ganhou frete grátis")
else:
    print("O frete será cobrado")

#Exercício 6: Sinal de Trânsito Simples Enunciado: Crie uma variável sinal = "vermelho". 
#Se o sinal for igual a "verde", exiba "Siga". Se não, exiba "Pare". 

sinal = input("Qual a cor do farol (verde/amarela/vermelha)").lower()
if sinal == "verde":
    print("Siga")
elif sinal == "amarelo":
    print("Atenção")
elif sinal == "vermelho":
    print("Pare")
else:
    print("Opção invalida")
