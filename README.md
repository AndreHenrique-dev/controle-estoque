# 📦 Controle de Estoque

Sistema de controle de estoque desenvolvido em **Python**, com integração ao **MySQL**, permitindo o gerenciamento de produtos por meio de uma interface interativa no terminal.

O projeto foi desenvolvido com o objetivo de praticar lógica de programação, modularização, manipulação de bancos de dados relacionais e operações CRUD.

## 🚀 Funcionalidades

O sistema possui as seguintes operações:

- **Cadastrar produtos:** registra novos produtos no banco de dados.
- **Listar produtos:** consulta e exibe os produtos cadastrados.
- **Atualizar produtos:** permite modificar as informações de um produto existente.
- **Excluir produtos:** remove produtos do estoque mediante confirmação.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| MySQL | Banco de dados relacional |
| MySQL Connector/Python | Comunicação entre Python e MySQL |
| python-dotenv | Gerenciamento de variáveis de ambiente |

## 📁 Estrutura do projeto

```text
controle-estoque/
│
├── app/
│   ├── database.py       # Conexão com o banco de dados
│   ├── services.py       # Operações e regras do sistema
│   ├── ui.py             # Elementos visuais do terminal
│   └── validators.py     # Validação de entradas
│
├── main.py               # Arquivo principal
├── requirements.txt      # Dependências do projeto
├── .env                  # Variáveis de ambiente
└── .gitignore
```

### Organização dos módulos

- **database.py:** estabelece a conexão com o banco de dados MySQL.
- **services.py:** concentra as funcionalidades de gerenciamento do estoque e as operações CRUD.
- **ui.py:** contém funções responsáveis pela apresentação visual no terminal.
- **validators.py:** reúne funções para validação e tratamento das entradas do usuário.
- **main.py:** controla a execução do programa e a navegação pelo menu principal.

## 🗄️ Banco de dados

O projeto utiliza MySQL para armazenar as informações dos produtos.

A tabela `estoque` possui a seguinte estrutura:

| Campo | Tipo | Descrição |
|---|---|---|
| id | INT | Identificador único e automático |
| codigo | VARCHAR(5) | Código do produto |
| nome | VARCHAR(20) | Nome do produto |
| preco | DECIMAL(7,2) | Preço do produto |
| quantidade | INT | Quantidade disponível |

### Criação da tabela

```sql
CREATE DATABASE controle_estoque;

USE controle_estoque;

CREATE TABLE estoque (
    id INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    codigo VARCHAR(5) NOT NULL UNIQUE,
    nome VARCHAR(20) NOT NULL UNIQUE,
    preco DECIMAL(7,2) UNSIGNED NOT NULL,
    quantidade INT UNSIGNED DEFAULT 0 NOT NULL
);
```

## ⚙️ Instalação e configuração

### 1. Pré-requisitos

Antes de executar o projeto, você precisará ter instalado:

- Python 3.
- MySQL Server.
- Git.

### 2. Clone o repositório

```bash
git clone https://github.com/AndreHenrique-dev/controle-estoque.git
```

Entre na pasta:

```bash
cd controle-estoque
```

### 3. Instale as dependências

```bash
pip install mysql-connector-python python-dotenv
```

### 4. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
DB_HOST=localhost
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
DB_NAME=controle_estoque
```

Substitua os valores pelas credenciais e pelo banco de dados configurados no seu MySQL.

**Importante:** não compartilhe ou publique seu arquivo `.env`, pois ele contém informações de acesso ao banco de dados.

### 5. Execute o projeto

Com o banco de dados configurado e as dependências instaladas, execute:

```bash
python main.py
```

## 💡 Conceitos praticados

Durante o desenvolvimento, foram trabalhados conceitos importantes para o desenvolvimento backend:

- Programação modular e organização de responsabilidades.
- Funções, estruturas condicionais e estruturas de repetição.
- Manipulação e validação de dados.
- Consultas SQL parametrizadas.
- Operações CRUD (Create, Read, Update e Delete).
- Conexão e comunicação com banco de dados.
- Tratamento de exceções.
- Controle de transações com `commit()` e `rollback()`.
- Gerenciamento de cursores e conexões.

## 🔮 Próximos passos

O projeto também serve como base para estudos e implementações futuras, incluindo:

- Implementação de testes automatizados.
- Aprimoramento do gerenciamento de conexões.
- Desenvolvimento de uma API REST utilizando FastAPI.
- Expansão das funcionalidades de gerenciamento de estoque.

---

**Desenvolvido por [Andre Henrique](https://github.com/AndreHenrique-dev)**

Projeto pessoal desenvolvido para fins de aprendizado e evolução na área de desenvolvimento backend.
