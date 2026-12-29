#Funçoes (def e return)

'''
def calcular_total(carrinho: list[dict]) -> float:
    total = 0.0
    for item in carrinho:
        total += item["preco"]
    return total

def aplicar_desconto(total: float) -> float:
    if total >= 100:
       return total * 0.90
    if total <= 100:
        return total * 0.95
    return total



carrinho = [
    {"nome": "Cafe", "preco": 20.0},
    {"nome": "Arroz", "preco": 8.0},
    {"nome": "Azeite", "preco": 10.0}  
]

subtotal = calcular_total(carrinho)
final = aplicar_desconto(subtotal)

print(f"Subtotal: R${subtotal:.2f}")
print(f"Total com desconto: R${final:.2f}")'''


#Parametro padrao e cuidado com mutaveis

"""def adicionar_item(nome: str, preco: float, carrinho: list[dict] | None = None) -> list[dict]:
    if carrinho is None:
        carrinho = []
    carrinho.append({"nome": nome, "preco": preco})
    return carrinho


c1 = adicionar_item("Cafe", 20.0)
c2 = adicionar_item("Arroz", 8.0, c1)
c3 = adicionar_item("Azeite", 10.0, )


print(c1)
print(c2)
print(c3)"""


#Try/Except Isolar falhas sem derrubar o script

"""def converter_preco(valor_texto: str) -> float | None:
    try: 
        preco = float(valor_texto.replace(",", "."))
        if preco < 0:
            return None
        return preco
    except ValueError:
        return None


valor = input("Digite o preço do produto: ")
preco = converter_preco(valor)
print(f"Preço convertido: {preco}")
print(type(preco))


#Ponte para with open


def salvar_resumo(caminho: str, texto: str) -> None:
    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write(texto)


resumo = "Resumo do pedido:\n- Cafe: R$20.00\n- Arroz: R$8.00\n- Azeite: R$10.00\nTotal: R$38.00"
salvar_resumo("resumo.txt", resumo) #salvo na pasta atual!
"""

#Exercicio Aula 3:
"""Uma função calcular_total(carrinho) que some os preços usando try/except (ignorando ou registrando item com preço inválido em vez de quebrar).

Uma função aplicar_desconto(total, minimo=100.0, percentual=0.10).

Uma chamada de teste com um carrinho que tenha pelo menos 1 preço inválido (ex.: "abc" ou None) para ver o script continuar rodando."""

def adicionar_item(nome: str, preco: float, carrinho: list[dict] | None = None) -> list[dict]:
    if carrinho is None:
        carrinho = []
    carrinho.append({"nome": nome, "preco": preco})
    return carrinho


def calcular_total(carrinho: list[dict]) -> float:
    try:
        total = 0.0
        for item in carrinho:
            total += item["preco"]
        return total
    except KeyError:
        print("Erro: Um item no carrinho não possui a chave 'preco'.")
        return 0.0


def aplicar_desconto(total: float) -> float:
    if total >= 100:
        return total * 0.10
    return total


def adicionar_carrinho(nome: str, preco: str, carrinho: list[dict]) -> list[dict]:
    try:
        preco_float = float(preco)
        if preco_float < 0:
            raise ValueError("Preço não pode ser negativo.")
        carrinho.append({"nome": nome, "preco": preco_float})
    except ValueError as e:
        print(f"Erro ao adicionar item: {e}")
    return carrinho


v1 = input("Digite o nome do produto: ")
v12 = input("Digite o preço do produto: ")

carrinho = [
    {"nome": "Forda ka", "preco": 50.0},
    {"nome": "Fiat Uno", "preco": 80.0}, 
    {"nome": "Volkswagen Gol", "preco": 150.0}
]

adicionar_item(v1, float(v12), carrinho)
total = calcular_total(carrinho) - aplicar_desconto(calcular_total(carrinho))

print("Carrinho atualizado:", carrinho)
print("Total da compra:", calcular_total(carrinho))
print("Total com desconto:", aplicar_desconto(calcular_total(carrinho)))
print("Total final:", total)


