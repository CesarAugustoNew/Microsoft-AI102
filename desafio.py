#Exercício 1: O Clássico "FizzBuzz" Crie um laço for que conte de 1 a 50.
# Se o número for múltiplo de 3, em vez do número, exiba a palavra "Fizz".
# Se o número for múltiplo de 5, exiba "Buzz".
# Se o número for múltiplo de 3 E de 5 ao mesmo tempo, exiba "FizzBuzz".
# Caso contrário, exiba apenas o número.

numero = 0
while numero < 50:
    numero = numero + 1
    if numero % 3 == 0 and numero % 5 == 0:
        print("FizzBuzz")
    elif numero % 3 == 0:
        print("Fizz")
    elif numero % 5 == 0:
        print("Buzz")
    else:
        print(numero)


#Exercício 2: O Caracol no Poço Um caracol caiu em um poço de 10 metros de
#profundidade. Durante o dia, ele sobe 3 metros. Porém, à noite, ele dorme e escorrega 2
#metros para baixo. Crie um laço while que simule a subida do caracol dia após dia. O loop
#deve contar e exibir quantos dias ele levou para finalmente sair do poço (ou seja, atingir ou
#passar de 10 metros).

metros = 10
contagem_dia = 1
caracol = 0

while True:
    if caracol < metros:
        caracol = caracol + 1
        print(f"Caracol subiu {caracol} Metros, Dia {contagem_dia}")
        contagem_dia = contagem_dia + 1
    else:
        print("Caracol chegou no topo")
        break


#Exercício 3: A Bolinha de Borracha Você soltou uma bolinha de borracha de uma altura
#de 20 metros. Toda vez que ela bate no chão, ela quica e volta a apenas metade (50%) da
#altura anterior. Crie um laço while que calcule quantas vezes a bolinha precisa quicar até
#que a altura do quique seja menor que 0.1 metro. Exiba a quantidade de quiques no final.



#Exercício 4: O Detetive de Números Primos Um número primo é aquele que só pode ser
#dividido por 1 e por ele mesmo (como 7 ou 11). Crie uma função chamada
#e_primo(numero). Dentro dela, use um laço for para tentar dividir o número por todos os
#valores menores que ele. Se a divisão der resto zero em algum momento, ele não é primo.
#A função deve retornar True se for primo e False se não for.

#Exercício 5: O Caixa Eletrônico Inteligente Crie uma função calcular_notas(valor_saque).
#O caixa só tem notas de 50, 20, 10 e 1. A função deve calcular a menor quantidade possível
#de notas para entregar o valor pedido. (Dica: use a divisão inteira // e o resto da divisão %
#de forma sequencial para ir "tirando" os valores maiores primeiro). Imprima quantas notas
#e cada valor foram entregues.

#Exercício 6: Inversor de Senhas (Palíndromo) Crie uma função chamada
#verificar_palindromo(palavra) que verifique se uma palavra é lida da mesma forma de trás
#ara frente (como "arara" ou "radar"). Use um laço for e o comando range caminhando de
#trás para frente (com passo negativo) para construir a palavra invertida em uma nova
#variável. Depois, use um if para verificar se a palavra original é igual à invertida e retorne o
#esultado.

#Exercício 7: O Salário Flutuante Um funcionário ganha um salário base de R$ 1.000,00. O
#sistema da empresa aplica um bônus de 10% no primeiro mês. No segundo mês, devido a
#um ajuste de impostos, o sistema aplica um desconto de 10% sobre o salário atual que ele
#estava recebendo. Crie uma função calcular_salario(valor_inicial) que aplique esses dois
#cálculos em sequência e retorne o valor final. Imprima o resultado na tela. O valor final
#voltou para os R$ 1.000,00 originais? Deixe um comentário no seu código explicando o que
#a matemática fez aqui.

#Exercício 8: O Validador de Anos Bissextos Crie uma função e_bissexto(ano) que receba
#m ano inteiro e retorne True se ele for bissexto ou False caso não seja. As regras oficiais
#de um ano bissexto são:
#
#. O ano deve ser divisível por 4.
#2. Porém, se o ano for divisível por 100, ele NÃO é bissexto (ex: 1900, 2100).
#3. A exceção da regra 2: se o ano for divisível por 400, ele VOLTA a ser bissexto (ex:
#2000). Depois, no programa principal, faça um laço for do ano 1890 até 2010 e
#imprima na tela apenas os anos que passaram na validação da sua função.

#Exercício 9: A Caminhada Fracionada (O Loop Interminável) Crie um laço while que
#inicie uma variável x = 0.0 e vá somando exatos 0.1 a cada volta do loop. A condição do seu
#laço deve ser: continue rodando enquanto x for diferente de 1.0 (while x != 1.0:). Dentro do
#laço, mande imprimir o valor de x. Rode o código. Se o programa "surtar" e não parar mais
#de rodar, pare-o manualmente fechando o terminal ou apertando Ctrl+C. Descubra por que
#o Python não parou no 1.0 e altere seu código para consertar esse problema sem mudar a
#regra do while.

#Exercício 9: A Caminhada Fracionada (O Loop Interminável) Crie um laço while que
#inicie uma variável x = 0.0 e vá somando exatos 0.1 a cada volta do loop. A condição do seu
#laço deve ser: continue rodando enquanto x for diferente de 1.0 (while x != 1.0:). Dentro do
#laço, mande imprimir o valor de x. Rode o código. Se o programa "surtar" e não parar mais
#de rodar, pare-o manualmente fechando o terminal ou apertando Ctrl+C. Descubra por que
#o Python não parou no 1.0 e altere seu código para consertar esse problema sem mudar a
#regra do while.



