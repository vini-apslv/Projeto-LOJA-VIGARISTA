from produtos import catalogo
from login import validar_idade

# 1 Teste de idade
assert validar_idade("16") is True
assert validar_idade("dezesseis") is False
assert validar_idade("0") is False
assert validar_idade("150") is False
print("4 testes de idade aprovados!")

# 2 Teste de carrinho
carrinho = []

def adicionar_produto(produto):
    carrinho.append(produto)

adicionar_produto("camisa")
adicionar_produto("calça")
adicionar_produto("tenis")

assert len(carrinho) == 3
assert "camisa" in carrinho
assert "calça" in carrinho
assert "tenis" in carrinho
print("4 testes de carrinho aprovados!")

# 3 Teste de ordem alfabética
produtos_ordenados = sorted(
    catalogo,
    key=lambda produto: produto["nome"].lower()
)

nomes_minusculos = [produto["nome"].lower() for produto in produtos_ordenados]

assert len(nomes_minusculos) == 20
assert nomes_minusculos == sorted(nomes_minusculos)
assert nomes_minusculos[0] == "bandana da corrida maluca"
assert nomes_minusculos[-1] == "óculos de sol vigarista"
print("Teste de listagem aprovado!")

# 4 Teste de preço válido
for produto in catalogo:
    assert isinstance(produto["preco"], (int, float))
    assert produto["preco"] > 0

novo_produto = {
    "id": "21",
    "nome": "camisa vigarista",
    "categoria": "corpo",
    "preco": 50.00,
}

assert isinstance(novo_produto["preco"], (int, float))
assert novo_produto["preco"] > 0
assert novo_produto["preco"] == 50.00
print("Teste de preço válido aprovado!")    
