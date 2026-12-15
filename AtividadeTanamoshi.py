cardapio = {"nome": "sushi", "preco": 34.55, "nome2": "camarão", "preco2": 22.55, "nome3": "Temaki","preco3": 16.9}

print("O nosso cardapio é: ")
print(cardapio["nome"], "-", "R$", cardapio["preco"])
print(cardapio["nome2"], "-", "R$", cardapio["preco2"])
print(cardapio["nome3"], "-", "R$", cardapio["preco3"])

conta = 0


while True:
    escolha = input("Digite a sua escolha: ")
    if escolha == cardapio["nome"]:
        conta = conta + cardapio["preco"]
    if escolha == cardapio["nome2"]:
        conta = conta + cardapio["preco2"]
    if escolha == cardapio["nome3"]:
        conta = conta + cardapio["preco3"]
    controle = input("Você quer mais alguma coisa? sim ou não?")
    if not controle == "sim":
        break

print("Conta:")
print(f"Total: {conta:.2f}")