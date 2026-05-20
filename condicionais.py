#Condicionais if/else
#Estrutura de Decisão Simples

idade = int(input("Digite a sua idade:"))

if idade >= 18:
    print("Acesso Liberado")
else:
    print("Acesso Negado")


#Estrutura de Repetição Composta

cor = input("Digite uma cor do semáforo (verde/amarelo/vermelho): ")
if cor == "verde":
    print("Pode passar, o caminho está livre.")
elif cor == "amarelo":
    print("Atenção! Diminua a velocidade.")
elif cor == "vermelho":
    print("Pare o carro imediatamente.")  
else:
    print("Opção invalida")  

#Duas Regras aplicadas
print("---Financiamento de Veiculo---")
salario = float(input("Qual é o seu salário ? R$"))
nome_limpo = input("Seu nome está limpo? (sim/não):").lower()

if salario >= 3000.00 and nome_limpo == "sim":
    print("Financiamento Aprovado")
else:
    print("Financiamento Negado")