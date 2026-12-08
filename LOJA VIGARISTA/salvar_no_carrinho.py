# O import csv serve para trazer a biblioteca padrão de manipulação de arquivos CSV, permitindo ler e escrever dados estruturados em formato de planilha. Resumindo, é a caixa de ferramentas que ajuda a organizar os dados no arquivo.
import csv

# função para salvar os produtos selecionados no carrinho (criar o arquivo csv), com with open (abrir um arquivo), carrinho csv (nome do arquivo que será abertro), "a" (append, ou adicionar novas informações no carrinho sempre no final do arquivo, ou caso o carrinho.csv ainda nao tenha sido criado, o "a" cria ele), newline (faz com que o python não pule linhas, organizando linha por linha), encoding=utf-8 (codificação dos caracteres, para acentos ou emojis não ficarem bugados), as arquivo (apelido que é criado com o arquivo que foi aberto) 
def salvar_no_carrinho(produto):
    with open("carrinho.csv", "a", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow([produto["id"], produto["nome"], produto["categoria"], produto["preco"]])
        # escritor = csv.writer (preparação para a escrita no csv, formatanto as informações em formato de planilha), escritor.writerow (é a nova linha que será criada, com as informações do produto escolhido pelo usuário)
