estoque_produtos = {
    1 : {"nome": "Camisa do Brasil", "preco": 400.00, "quantidade": 60},
    2 : {"nome": "Camisa do Paraguai", "preco": 120.00, "quantidade": 15},
    3 : {"nome": "Camisa do Cabo Verde", "preco":200.00, "quantidade": 18}
}

carrinho = []
subtotal = 0
while True:

    print("*"*30)
    print(" Seja Bem Vindo a minha Loja  ")
    print("*"*30)
    print(" [1] Vizualizar estoque.")
    print(" [2] Adicionar item ao carrinho.")
    print(" [3] Vizualizar Carrinho.")
    print(" [4] Finalizar Compra.")
    print(" [0] Sair do sistema.")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        print(" Vizualizando Estoque!")
        for chave, valor in estoque_produtos.items():
            print(f"{chave}:{valor}")

    elif opcao == 2:
        print("Adicionando itens ao carrinho!")
        id_produto = int(input("Qual ID do produto você deseja comprar? "))
        if id_produto in estoque_produtos:
            qtd_produto = int(input("Quantas unidades voce deseja?"))
            if qtd_produto <= 0:
                print("Quantidade inválida!")
            elif qtd_produto <= estoque_produtos[id_produto]["quantidade"]:
                item = {
                    "qtd" : qtd_produto,
                    "nome" : estoque_produtos[id_produto]["nome"],
                    "preco": estoque_produtos[id_produto]["preco"],
                    "preco_total": qtd_produto * estoque_produtos[id_produto]["preco"]
                }
                carrinho.append(estoque_produtos[id_produto])
                estoque_produtos[id_produto]["quantidade"] -= qtd_produto
                print(item)
            else:
                print(f"Quantidade indisponivel,temos apenas {estoque_produtos[id_produto]} no estoque.")
        else:
            print("Id informado não existe no estoque!")

    elif opcao == 3:
        if carrinho:
            print(" vizualizando carrinho!")
            for i in carrinho:
                print(f"{i["qtd"]}x {i["nome"]} no valor de R${i["preco"]}(cada)\ntotal R${i["preco_total"]}")
                if subtotal != i["preco_total"]:
                    subtotal += i["preco_total"]
                print(f"Subtotal da compra R$ {subtotal}")
            else:
                print("carrinho vazio!")

    elif opcao == 4:
            print("Finalizando Compra!")
            if not carrinho:
                print(" o seu carrinho ainda esta vazio,nao e possivel finalizar a compra")
            else:
                desconto = 0
                cupom = input("digite o cupom de desconto ou caso nao tenha um,pressione enter.")
                if cupom == "DEV10":
                    desconto = subtotal * 0.1
                    print("cupom invalido: voce obteve 10% de desconto")
                elif cupom == "DEV20" and subtotal > 500:
                    desconto = subtotal * 0.2
                    print("cupom valido: voce obteve 20% de desconto")
                elif len (cupom) == 0: # len conta os caracteres
                    print("nenhum cupom foi adicionado")
                else:
                    print("cupom invalido.nenhum desconto foi adicionado")


                print("-------RESUMO DO PEDIDO-------")
                print(f" subtotal da compra : R${subtotal:.2f}")
                print(f"desconto : R${desconto:.2f}")
                print(f"valor final : R${ subtotal-desconto :.2f}")
                print("-" * 30)
                carrinho.clear()



    elif opcao == 0:
        print("Saindo do sistema...")
        break
    else:
        print("Opçao inválida!")