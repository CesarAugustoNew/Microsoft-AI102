#Exercício 1: Contando até 10 Enunciado: Use o laço for e a função range para exibir na tela os números de 1 até 10, um em cada linha. 
#(Lembrete: o range para um número antes!) 

for numero in range(1, 11):
    print(f"Contando {numero}")

#Exercício 2: O Loop while de Segurança Enunciado: Crie uma variável contador = 1. 
#Use o laço while para repetir o print do valor dessa variável enquanto ela for menor ou igual a 5. 
#Não esqueça de somar 1 ao contador a cada volta (contador = contador + 1). 

contador = 1
while contador <= 5:
    print(f"{contador}")
    contador = contador + 1

#Exercício 3: Pulando de 2 em 2 Enunciado: Use o laço for e o terceiro argumento do range para mostrar apenas os números pares de 2 até 12 (ou seja, andando de 2 em 2). 

for numero in range(2, 13, 2):
    print(numero)

#Exercício 4: Repetição de Texto Fixo Enunciado: Faça um programa usando o laço for que exiba a mensagem "Programando em Python! " exatamente 4 vezes na tela. ]

for enunciado in range(1, 5):
    print("Programando em Python")

#Exercício 5: Contagem Regressiva Simples Enunciado: 
#Crie um laço for que conte de 3 até 1 de trás para frente e, logo em seguida, fora do laço, mostre a palavra "Decolou!"

for contagem in range(3, 0, -1):
    print(f"Contagem regressiva {contagem}")

print("Decolou!")

#Exercício 6: Forçando a Saída com Break Enunciado: Crie um loop infinito usando while True. Dentro dele, faça um print da frase "Rodando...". 
#Logo na linha seguinte, use o comando break para interromper o loop imediatamente. Veja o que acontece. 
while True:
    print("Rodando...")
    break
