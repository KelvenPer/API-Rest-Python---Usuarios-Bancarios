API de Usuários Bancários e CLI
Este projeto consiste em uma API RESTful para gerenciar usuários bancários e um cliente de linha de comando (CLI) para interagir com ela. A API foi desenvolvida com FastAPI e o cliente em Python, utilizando a biblioteca requests.

🚀 Funcionalidades
A API suporta as seguintes operações CRUD (Create, Read, Update, Delete):

Criar um novo usuário.

Ler todos os usuários ou buscar um usuário específico por ID.

Atualizar as informações de um usuário existente.

Deletar um usuário do sistema.

O CLI oferece uma interface de menu simples para executar todas essas operações.

🛠️ Pré-requisitos
Antes de começar, certifique-se de que você tem o Python 3.8+ e o pip instalados na sua máquina.

⚙️ Instalação
Clone este repositório (ou crie os arquivos main.py e cli.py manualmente).

Instale as dependências necessárias para a API e para o cliente.

pip install "fastapi[all]" requests

🖥️ Como Executar
O projeto é composto por dois scripts que devem ser executados em terminais separados.

1. Iniciar a API
Abra um terminal e execute o seguinte comando para iniciar o servidor do FastAPI. O servidor rodará em http://127.0.0.1:8000.

uvicorn main:app --reload

O main:app refere-se ao arquivo main.py e à instância do FastAPI chamada app.

A flag --reload permite que o servidor reinicie automaticamente a cada alteração no código.

Você pode acessar a documentação interativa da API em http://127.0.0.1:8000/docs para testar os endpoints diretamente.

2. Iniciar a Aplicação CLI
Com a API rodando no primeiro terminal, abra um segundo terminal e execute o cliente CLI:

python cli.py

O menu interativo será exibido, permitindo que você execute todas as operações CRUD.

📂 Estrutura do Projeto
.
├── main.py        # Código da API (backend)
├── api.py        # Código da API (backend)
├── app.py         # Código do cliente CLI (frontend)
└── README.md      # Este arquivo de documentação

🌐 Endpoints da API
A API expõe os seguintes endpoints:

Método HTTP

Endpoint

Descrição

POST

/users/

Cria um novo usuário

GET

/users/

Retorna uma lista de todos os usuários

GET

/users/{user_id}

Retorna um usuário específico por ID

PUT

/users/{user_id}

Atualiza as informações de um usuário

DELETE

/users/{user_id}

Deleta um usuário do sistema

💻 Tecnologias Utilizadas
Python 3.10+: Linguagem de programação

FastAPI: Framework web para construir a API

Pydantic: Biblioteca para validação de dados

Uvicorn: Servidor web para o FastAPI

Requests: Biblioteca para fazer requisições HTTP no cliente CLI

💡 Próximos Passos
Para melhorar este projeto, você pode considerar as seguintes adições:

Persistência de Dados: Substituir o dicionário em memória por um banco de dados real (como SQLite, PostgreSQL ou MongoDB) para que os dados não sejam perdidos ao reiniciar o servidor.

Autenticação e Autorização: Adicionar endpoints para login de usuários e proteger rotas para que apenas usuários autenticados possam realizar operações.

Testes Unitários: Criar testes para os endpoints da API para garantir que tudo funcione como esperado.