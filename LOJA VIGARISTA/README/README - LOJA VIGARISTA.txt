========================================================================
LOJA VIGARISTA
========================================================================

------------------------------------------------------------------------
SOBRE O PROJETO
------------------------------------------------------------------------

Sistema de loja virtual desenvolvido em Python para rodar direto no
terminal. Nele, o usuário pode fazer login, navegar pelos produtos,
montar um carrinho de compras, pedir trocas e entrar em contato com o
suporte. Durante o uso, o sistema salva os itens do carrinho em uma
planilha (.csv).

------------------------------------------------------------------------
FUNCIONALIDADES
------------------------------------------------------------------------
- Login e Perfil: Autenticação de acesso ao sistema e visualização/edição
  dos dados do usuário.
- Catálogo e Destaques: Listagem completa dos produtos disponíveis e
  filtro específico para exibição dos produtos mais caros.
- Carrinho de Compras: Adição de itens, gerenciamento da lista de
  compras e cálculo automático dos valores.
- Trocas e Contato: Módulo para solicitação de trocas de produtos e
  canal de contato/suporte ao cliente.
- Persistência e Relatórios: Gravação automática dos registros do
  carrinho em arquivo .csv 

------------------------------------------------------------------------
COMO EXECUTAR O PROJETO
------------------------------------------------------------------------
Pré-requisitos:
- Ter o Python 3 instalado na máquina.
- Um editor de código como o VS Code (opcional, mas recomendado).

Passo a passo:
1. Abra a pasta do projeto no VS Code (File > Open Folder).
2. Abra o terminal 
3. Execute o arquivo principal do projeto:
   python main.py
   (Caso o nome do seu arquivo principal seja diferente de main.py,
   substitua pelo nome correto.)

------------------------------------------------------------------------
ESTRUTURA DE ARQUIVOS
------------------------------------------------------------------------
loja-vigarista/
|-- carrinho.py                  (Gerenciamento dos itens e cálculo do carrinho)
|-- contato.py                   (Canal de atendimento e suporte ao cliente)
|-- login.py                     (Autenticação e acesso de usuários)
|-- main.py                      (Arquivo principal com a lógica do sistema))
|-- menu_principal.py            (Navegação e exibição das opções do sistema)
|-- perfil.py                    (Visualização e gerenciamento dos dados do perfil)
|-- produtos_mais_caros.py       (Filtro ou ranking dos produtos de maior valor)
|-- produtos.py                  (Catálogo e listagem dos produtos disponíveis)
|-- salvar_no_carrinho.py        (Lógica para adicionar e registrar itens no carrinho)
|-- trocas.py                    (Solicitação e processamento de trocas de produtos)
|-- carrinho.csv                 (Relatório/recibo gerado pelo sistema)
|-- README.txt                   (Documentação e instruções gerais do projeto)
------------------------------------------------------------------------
EQUIPE
------------------------------------------------------------------------

- Scrum Master = Guilherme Messias
- Testadora = Isabella Coutinho
- Dev 1 = Beatriz Almeida
- Dev 2 = Vinicius Aparecido
- Product Owner = Andrey Luiz

------------------------------------------------------------------------
LICENÇA / USO
------------------------------------------------------------------------
Projeto desenvolvido para fins acadêmicos e de aprendizagem em
programação Python.
========================================================================