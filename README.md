# 📝 Timeline Web Application

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Flask-3.x-green)
![MySQL](https://img.shields.io/badge/MySQL-9.4-orange)
![Status](https://img.shields.io/badge/Status-v1.0-success)

> Aplicação web de timeline (feed de posts) desenvolvida como projeto de portfólio para demonstração de habilidades em desenvolvimento full-stack.

## 🚀 Versão Atual: v1.0 - Basic Timeline

### ✨ Funcionalidades

- ✅ CRUD completo de posts (Create, Read, Update, Delete)
- ✅ Timeline ordenada do mais recente para o mais antigo
- ✅ Data e hora automática de criação
- ✅ Interface moderna e responsiva com gradiente
- ✅ Confirmação antes de deletar posts
- ✅ Formulários estilizados e intuitivos

## 🛠️ Tecnologias Utilizadas

### Back-end
- **Python 3.12**
- **Flask 3.x** - Framework web minimalista
- **MySQL 9.4** - Banco de dados relacional
- **mysql-connector-python** - Driver MySQL para Python

### Front-end
- **HTML5** - Estrutura semântica
- **CSS3** - Estilização com gradientes e animações
- **Jinja2** - Template engine do Flask

## 📋 Pré-requisitos

- Python 3.7 ou superior
- MySQL 8.0 ou superior
- pip (gerenciador de pacotes Python)

## 🔧 Instalação

### 1. Clone o repositório
```bash
git clone https://github.com/isaac.lkt/timeline-project.git
cd timeline-project
```

### 2. Instale as dependências
```bash
pip install -r requirements.txt
```

### 3. Configure o banco de dados

Execute o seguinte SQL no MySQL:
```sql
CREATE DATABASE timeline_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE timeline_db;

CREATE TABLE posts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE INDEX idx_created_at ON posts(created_at DESC);
```

### 4. Configure as credenciais do MySQL

Copie o arquivo de exemplo e configure suas credenciais:
```bash
# No Windows PowerShell:
Copy-Item config.example.py config.py

# No Linux/Mac:
cp config.example.py config.py
```

Edite o arquivo `config.py` e atualize com suas credenciais do MySQL.

### 5. Execute a aplicação
```bash
python app.py
```

Acesse no navegador: **http://localhost:5000**

## 📁 Estrutura do Projeto
```
timeline-project/
├── models/
│   └── post_model.py       # Funções de manipulação de posts no banco
├── static/
│   └── css/
│       └── style.css       # Estilos CSS da aplicação
├── templates/
│   ├── base.html           # Template base (herança)
│   ├── timeline.html       # Página principal com lista de posts
│   ├── create.html         # Formulário de criação
│   └── edit.html           # Formulário de edição
├── .gitignore              # Arquivos ignorados pelo Git
├── app.py                  # Aplicação Flask principal
├── config.example.py       # Exemplo de configuração
├── db.py                   # Gerenciamento de conexão MySQL
├── README.md               # Documentação do projeto
└── requirements.txt        # Dependências Python
```

## 🎯 Roadmap - Próximas Versões

### v1.1 - Timeline Visual (Planejada)
- Página de visualização em formato timeline vertical
- Design inspirado em redes sociais
- Animações e transições suaves

### v2.0 - Authentication (Planejada)
- Sistema de cadastro de usuários
- Login e logout com sessões
- Hash de senha com bcrypt
- Posts vinculados ao autor
- Perfil de usuário

### v3.0 - Architecture (Planejada)
- Blueprints do Flask
- Separação avançada de responsabilidades
- Variáveis de ambiente com python-dotenv
- Tratamento de erros profissional
- Logs estruturados

### v4.0 - REST API (Planejada)
- API REST completa
- Endpoints JSON
- Códigos de status HTTP adequados
- Documentação com Swagger/OpenAPI
- Autenticação via JWT

### v5.0 - Modern Front-end (Planejada)
- Front-end separado (SPA)
- Consumo da API REST
- Framework JavaScript moderno
- Timeline dinâmica em tempo real

## 🎓 Conceitos Aplicados

### Programação
- Separação de responsabilidades (MVC simplificado)
- Funções reutilizáveis e modulares
- Tratamento de erros com try/except
- Documentação com docstrings

### Banco de Dados
- Modelagem relacional
- Operações CRUD
- Índices para otimização de queries
- Prevenção de SQL Injection com parâmetros

### Web Development
- Rotas HTTP (GET/POST)
- Templates dinâmicos com Jinja2
- Formulários HTML
- CSS moderno (gradientes, hover effects, responsividade)

### Boas Práticas
- Código limpo e organizado
- Nomenclatura em inglês
- Comentários em português
- Versionamento semântico (SemVer)
- Separação de credenciais

## 👨‍💻 Autor

Desenvolvido por **[Isaac Klimiont]** como projeto de portfólio para demonstração de habilidades em desenvolvimento web full-stack.

## 📄 Licença

Este projeto foi desenvolvido para fins educacionais e de portfólio.

---

**Versão:** v1.0 - Basic Timeline  
**Data:** Janeiro 2026  
**Status:** ✅ Funcional e pronto para uso
```

