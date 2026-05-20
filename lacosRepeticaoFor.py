#Laços de Repetição (for/range)

for numero in range(1, 4):
    print(f"Contando com for: {numero}")

#Laços de Repetição WHILE
while True:
    comando = input("Digite 'sacar' para dinheiro ou 'sair' para ir embora: ").lower()
    if comando == "sacar":
        print("Liberando notas")
    elif comando == "sair":
        print("Encerrando o sistema, volte sempre")
        break
    else:
        print("Opcao invalida")