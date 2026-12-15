def Cardapio(produtos) :
    print("-" * 45)
    print(f"{'Produto':<25}{'Preço':>20}")
    print("-"*45)
    for item in produtos:
        for nome in item:
            preco = item[nome]
            print(f"{nome:<25} R${preco:>15.2f}")
    print("-" * 45)   
#comando len (<objeto>) voltará a quantidade de itens em um objeto (neste caso, a qt de itens da lista)
    print(f"Total de itens:", len(produtos))   
    print("-" * 45) 

#criação de variaveis de controle do cardápio (dicionário dentro da list)
cardapio_lista = []
cardapio_lista.append({"arroz": 24.90})
cardapio_lista.append({"feijão": 8.5})
cardapio_lista.append({"macarrão": 5.75})
cardapio_lista.append({"café": 18.99})

Cardapio(cardapio_lista)

conta = 0

while True:
    escolha = input("Digite a sua escolha: ")
    if escolha in cardapio_lista:
        conta = conta + cardapio_lista
    controle = input("Você quer mais alguma coisa? sim ou não? ")
    if not controle == "sim":
        break

print("Conta:")
print(f"Total: {conta:.2f}")