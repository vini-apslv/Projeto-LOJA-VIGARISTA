#teste de idade

assert validar_idade ( "16" ) == True
assert validar_idade ("dezesseis") == False
assert validar_idade ("0" ) == False
assert validar_idade ("150" ) == False 

print ( "4 testes aprovado" ) 


#carrinho 

def adicionar_produto ( produto ):
       carrinho.append ( produto)  
#testes automaticos
assert len ( carrinho) == 3
assert "camisa"  in carrinho 
assert "calça" in carrinho 
assert "tenis" in carrinho 

print ("4 testes aprovados!") 




#teste de listagem em ordem alfabetica 


produtos_ordenados = sorted (
      catalogo,
      key=lambda produto: produto ["nome"].lower ( )    
)

nomes = [produto["nome"] for produto in produtos_ordenados]  
    
assert len ( nomes ) == 20
assert nomes == sorted (nomes, key=str.lower)
assert nomes [0] == "bandana da corrida maluca"
assert nomes [-1] == "vestido da penélope"

print ( "teste de listagem aprovado! ")




#teste de preço valido 

for produto in catalogo :
    assert produto ["preço"] > 0
    assert insinstance (produto["preço"],  ( int,  float)  )
#teste de cadastro com preço de R$ 50,00
novo_produto = {
       "id": "21",
       "nome": "camisa vigarista", 
       "categoria": "corpo" ,
       "preço": 50.00
  }    
assert novo_produto ["preço"]  == 50.00
assert novo_produto ["preço"] > 0

print ("teste de preço valido aprovado! " )
