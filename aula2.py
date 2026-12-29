#Litas (for e while)


compras = ["arroz", "feijão", "cafe"]

print(compras[0])  #primeiro 
print(compras[-1]) #ultimo

compras.append("macarrão") #adiciona no final
print(len(compras)) #qnt de itens na lista


#Laços FOR


precos = [12.0, 8.5, 25.0]
total = 0.0

for preco in precos:
    total += preco

print("Total", total)


#Laços WHILE


comando = ""

while comando != "sair":
    comando = input("Digite um comando (ou 'sair' para encerrar): ")
    if comando != "sair":
        print("Adicionado: ", comando)


#Dicionarios (dict)


produto = {
    "nome": "Cafe",
    "preco": 25.0,
    "em_estoque": True,
}

print(produto["nome"])
print(produto.get("desconto", 0))



#Exercicio Aula 2


carrinho = [
    {"nome": "Ford ka", "preco": 50.0},
    {"nome": "Fiat Uno", "preco": 40.0},
    {"nome": "Chevrolet Onix", "preco": 60.0}
]

total = 0

for item in carrinho:
    total += item["preco"]

print(f"Total da compra: R${total:.2f}")

if total >= 100:
    print("Você ganhou um desconto de 10%!")
    desconto = total * 0.9
    print(f"Total com desconto: R${desconto:.2f}")
else:
    print("Você não ganhou desconto.")
    print("Total a pagar: R${total:.2f}")


