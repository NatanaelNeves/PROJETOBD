# 📦 Sistema de Gestão de Estoque

> **Projeto de Banco de Dados** - Sistema completo com CRUD e proteção SQL Injection

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![MySQL](https://img.shields.io/badge/MySQL-8.0%2B-orange.svg)](https://www.mysql.com/)
[![License](https://img.shields.io/badge/License-Educational-green.svg)]()

---

## 🚀 Instalação Rápida (5 minutos)

### Para o Professor/Avaliador:

```bash
# 1. Clone o repositório
git clone https://github.com/SEU_USUARIO/sistema-gestao-estoque.git
cd sistema-gestao-estoque

# 2. Instale o banco de dados (Windows)
instalar_tudo.bat

# 3. Execute a aplicação
iniciar.bat
```

**Credenciais do banco:**
- Usuário: `root`
- Senha: `root`
- Banco: `gestao_estoque`

---

## 📋 Índice

- [Sobre o Projeto](#sobre-o-projeto)
- [Instalação Detalhada](#instalação-detalhada)
- [Como Usar](#como-usar)
- [Estrutura do Banco de Dados](#estrutura-do-banco-de-dados)
- [Funcionalidades CRUD](#funcionalidades-crud)
- [Proteção SQL Injection](#proteção-sql-injection)
- [Demonstração](#demonstração)
- [Requisitos do Projeto](#requisitos-do-projeto)

---

## 📖 Sobre o Projeto

Sistema de gerenciamento de estoque desenvolvido como projeto da disciplina de Banco de Dados, implementando:

- ✅ **5 Tabelas relacionadas** com integridade referencial
- ✅ **70+ registros** de dados iniciais
- ✅ **CRUD completo** para todas as entidades
- ✅ **Prepared Statements** para proteção contra SQL Injection
- ✅ **Triggers automáticos** para controle de estoque
- ✅ **Views** para relatórios gerenciais
- ✅ **Interface de usuário** amigável

---

## 💻 Instalação Detalhada

### Pré-requisitos

- **Python 3.8+** - [Download aqui](https://www.python.org/downloads/)
  - ⚠️ **IMPORTANTE:** Marcar "Add Python to PATH" durante instalação
- **MySQL 8.0+** - [Download aqui](https://dev.mysql.com/downloads/installer/)
  - Durante instalação, definir senha `root` para o usuário root

### Método 1: Instalação Automática (Windows)

```bash
# Duplo clique em:
instalar_tudo.bat
```

Este script irá:
1. Verificar Python e MySQL
2. Instalar dependências Python
3. Criar banco de dados
4. Inserir dados iniciais

### Método 2: Instalação Manual

#### Passo 1: Clone o repositório
```bash
git clone https://github.com/SEU_USUARIO/sistema-gestao-estoque.git
cd sistema-gestao-estoque
```

#### Passo 2: Instale as dependências Python
```bash
cd app
pip install -r requirements.txt
```

#### Passo 3: Crie o banco de dados

**Opção A - Via Terminal:**
```bash
mysql -u root -p < database/01_create_database.sql
mysql -u root -p < database/02_insert_data.sql
# Senha: root
```

**Opção B - Via MySQL Workbench:**
1. Abra MySQL Workbench
2. Conecte ao servidor local (senha: `root`)
3. File → Open SQL Script → `database/01_create_database.sql`
4. Execute (botão ⚡)
5. Repita para `database/02_insert_data.sql`

#### Passo 4: Configure a senha (se necessário)

Se sua senha do MySQL for diferente de `root`, edite `app/database.py`:
```python
# Linha 17
password: str = 'root'  # Altere aqui
```

### Verificar Instalação

```bash
# Testar conexão com banco
mysql -u root -p -e "USE gestao_estoque; SHOW TABLES;"

# Listar produtos cadastrados
mysql -u root -p -e "USE gestao_estoque; SELECT COUNT(*) FROM produtos;"
# Deve retornar: 25
```

---

## 🎮 Como Usar

### Iniciar a Aplicação

**Windows:**
```bash
# Duplo clique em:
iniciar.bat

# OU via terminal:
cd app
python main.py
```

**Linux/Mac:**
```bash
cd app
python3 main.py
```

### Menu Principal

```
======================================================================
  SISTEMA DE GESTÃO DE ESTOQUE
======================================================================

1️⃣  - Gerenciar Categorias
2️⃣  - Gerenciar Fornecedores
3️⃣  - Gerenciar Produtos
4️⃣  - Registrar Compra
5️⃣  - Registrar Venda
6️⃣  - Relatórios
0️⃣  - Sair
```

### Teste Rápido

1. Digite `3` (Gerenciar Produtos)
2. Digite `1` (Listar Produtos)
3. Visualize os 25 produtos cadastrados

---

---

## 🗄️ Estrutura do Banco de Dados

### Diagrama ER

```
┌─────────────┐
│ CATEGORIAS  │
├─────────────┤
│ id (PK)     │
│ nome        │
│ descricao   │
└──────┬──────┘
       │ 1
       │ N
┌──────┴──────────┐      ┌──────────────┐
│   PRODUTOS      │      │ FORNECEDORES │
├─────────────────┤  1   ├──────────────┤
│ id (PK)         │◄─────┤ id (PK)      │
│ nome            │  N   │ nome         │
│ preco_custo     │      │ cnpj (UK)    │
│ preco_venda     │      │ telefone     │
│ quantidade      │      │ email        │
│ categoria_id(FK)│      └──────────────┘
│ fornecedor_id(FK)│
└────┬─────┬──────┘
     │ 1   │ 1
     │ N   │ N
┌────┴─────────┐  ┌─────┴────────┐
│   COMPRAS    │  │    VENDAS    │
├──────────────┤  ├──────────────┤
│ id (PK)      │  │ id (PK)      │
│ produto_id(FK)│  │ produto_id(FK)│
│ quantidade   │  │ quantidade   │
│ valor_total  │  │ valor_total  │
│ data_compra  │  │ data_venda   │
└──────────────┘  └──────────────┘
```

### Tabelas e Relacionamentos

| Tabela | Registros | Descrição |
|--------|-----------|-----------|
| **categorias** | 5 | Classificação dos produtos |
| **fornecedores** | 5 | Empresas fornecedoras |
| **produtos** | 25 | Itens do estoque |
| **compras** | 15 | Entradas de estoque |
| **vendas** | 20 | Saídas de estoque |
| **TOTAL** | **70** | registros iniciais |

### Constraints Implementadas

- ✅ **Chaves Primárias (PK):** AUTO_INCREMENT em todas as tabelas
- ✅ **Chaves Estrangeiras (FK):** 4 relacionamentos com integridade referencial
- ✅ **Chaves Únicas (UK):** CNPJ dos fornecedores
- ✅ **NOT NULL:** Campos obrigatórios
- ✅ **CHECK:** Validação de valores (preços >= 0, quantidades > 0)
- ✅ **DEFAULT:** Valores padrão (quantidade = 0, ativo = TRUE)

---

## 🔧 Funcionalidades CRUD

### CREATE (Criar)
- ✅ Cadastrar categorias
- ✅ Cadastrar fornecedores
- ✅ Cadastrar produtos
- ✅ Registrar compras (atualiza estoque automaticamente)
- ✅ Registrar vendas (atualiza estoque automaticamente)

### READ (Ler)
- ✅ Listar todas as entidades
- ✅ Buscar produto por nome
- ✅ Relatório de estoque baixo
- ✅ Relatório de movimentações
- ✅ Relatório por categoria
- ✅ Histórico de compras e vendas

### UPDATE (Atualizar)
- ✅ Atualizar categorias
- ✅ Atualizar fornecedores
- ✅ Atualizar produtos (preços, quantidades)
- ✅ Ajustes manuais de estoque

### DELETE (Apagar)
- ✅ Excluir categorias (com validação de dependências)
- ✅ Excluir fornecedores (com validação de dependências)
- ✅ Excluir produtos (com confirmação)
- ✅ Excluir registros de compras/vendas

---

## 🔒 Proteção SQL Injection

O sistema utiliza **Prepared Statements** em todas as consultas SQL.

### Implementação

```python
# ✅ SEGURO - Usado no projeto
def buscar_produto(self, produto_id):
    query = "SELECT * FROM produtos WHERE id = %s"
    return self.db.fetch_one(query, (produto_id,))

# ❌ INSEGURO - NÃO usado
def buscar_produto_inseguro(self, produto_id):
    query = f"SELECT * FROM produtos WHERE id = {produto_id}"
    return self.db.fetch_all(query)
```

### Teste de Segurança

Tente inserir código malicioso no campo "Nome do Produto":
```
'; DROP TABLE produtos; --
```

**Resultado:** O sistema trata como texto, não como comando SQL! ✅

---

## 📸 Demonstração

### 1. Listagem de Produtos
```
+----+------------------------+------+----------+-------------+
| ID | Nome                   | Qtd  | Preço    | Categoria   |
+----+------------------------+------+----------+-------------+
|  1 | Mouse Wireless         |  45  | R$ 59.90 | Eletrônicos |
|  2 | Teclado Mecânico RGB   |  28  | R$ 299.90| Eletrônicos |
|  3 | SSD 480GB SATA         |  40  | R$ 369.90| Informática |
+----+------------------------+------+----------+-------------+
```

### 2. Relatório de Estoque Baixo
```
+----+------------------------+--------+--------+----------+
| ID | Produto                | Atual  | Mínimo | Comprar  |
+----+------------------------+--------+--------+----------+
|  5 | Pen Drive 32GB         |   8    |  20    |    12    |
| 16 | Cadeira Ergonômica     |   4    |   5    |     1    |
+----+------------------------+--------+--------+----------+
```

### 3. Registro de Venda
```
✅ Venda registrada com sucesso!
📦 Produto: Mouse Wireless
📊 Quantidade: 5
💰 Valor total: R$ 299.50
ℹ️  Estoque atualizado automaticamente: 50 → 45
```

---

## 📊 Requisitos do Projeto

### I. ✅ Justificativa pela Escolha do Projeto

O Sistema de Gestão de Estoque foi escolhido por sua **relevância prática** em diversos tipos de negócios, desde pequenos comércios até grandes empresas. Este sistema permite:

- **Controle eficiente** de produtos e suas quantidades
- **Gestão de fornecedores** e relacionamento comercial
- **Rastreamento de movimentações** (compras e vendas)
- **Prevenção de perdas** por falta ou excesso de estoque
- **Tomada de decisões** baseada em dados históricos
- **Otimização de custos** através do controle de compras

O projeto demonstra conceitos fundamentais de banco de dados relacional, incluindo relacionamentos entre entidades, integridade referencial e operações CRUD completas.

### II. ✅ Arquitetura do Banco de Dados

### Modelagem Conceitual

O sistema é composto por 5 tabelas principais:

1. **Categorias**: Classificação dos produtos
2. **Fornecedores**: Empresas que fornecem os produtos
3. **Produtos**: Itens do estoque
4. **Compras**: Registro de aquisições de produtos
5. **Vendas**: Registro de saídas de produtos

### Relacionamentos

- Categoria (1) -> (N) Produtos
- Fornecedor (1) -> (N) Produtos
- Produto (1) -> (N) Compras
- Produto (1) -> (N) Vendas

### III. ✅ Instância do Banco de Dados

**Scripts de dados:** `database/02_insert_data.sql`

| Entidade | Quantidade | Observação |
|----------|------------|------------|
| Categorias | 5 | Eletrônicos, Informática, Escritório, Móveis, Limpeza |
| Fornecedores | 5 | Com dados completos (CNPJ, telefone, endereço) |
| Produtos | 25 | Distribuídos entre as 5 categorias |
| Compras | 15 | Movimentações de entrada |
| Vendas | 20 | Movimentações de saída |
| **TOTAL** | **70** | registros |

### IV. ✅ CRUD Completo

**Implementação:** `app/main.py`

Todas as operações CRUD foram implementadas para cada entidade:
- **CREATE:** Métodos `cadastrar_*()` - linhas 150-280
- **READ:** Métodos `listar_*()` e `buscar_*()` - linhas 120-149
- **UPDATE:** Métodos `atualizar_*()` - linhas 290-380
- **DELETE:** Métodos `excluir_*()` - linhas 390-450

### V. ✅ Proteção SQL Injection

**Implementação:** `app/database.py`

Todas as consultas utilizam prepared statements:
```python
# Método execute_query (linha 74)
def execute_query(self, query: str, params: Optional[Tuple] = None):
    self.cursor.execute(query, params or ())
    self.connection.commit()

# Método fetch_all (linha 95)
def fetch_all(self, query: str, params: Optional[Tuple] = None):
    self.cursor.execute(query, params or ())
    return self.cursor.fetchall()
```

---

## 📁 Estrutura do Projeto

```
sistema-gestao-estoque/
│
├── README.md                      ← Você está aqui
├── INSTRUCOES_PROFESSOR.md        ← Guia para avaliação
├── INSTALACAO.md                  ← Guia de instalação detalhado
├── COMO_ENTREGAR.md               ← Orientações de entrega
│
├── iniciar.bat                    ← Executar aplicação (Windows)
├── instalar_banco.bat             ← Criar banco de dados
├── instalar_tudo.bat              ← Instalação completa automática
│
├── database/
│   ├── 01_create_database.sql     ← Criação do BD (tabelas, triggers, views)
│   └── 02_insert_data.sql         ← Dados iniciais (70+ registros)
│
├── app/
│   ├── main.py                    ← Aplicação principal (CRUD)
│   ├── database.py                ← Módulo de conexão segura
│   └── requirements.txt           ← Dependências Python
│
└── docs/
    └── manual_usuario.md          ← Manual completo do usuário
```

---

## 🎯 Recursos Extras

Além dos requisitos mínimos, o projeto implementa:

- ✅ **3 Triggers automáticos** para controle de estoque
- ✅ **3 Views** para relatórios gerenciais
- ✅ **Índices** otimizados para consultas
- ✅ **Validações** de regras de negócio
- ✅ **Interface amigável** com formatação de tabelas
- ✅ **Scripts de automação** para instalação

---

## 🐛 Solução de Problemas

### Erro: "python não é reconhecido"
**Solução:** Reinstale Python marcando "Add Python to PATH"

### Erro: "Access denied for user 'root'"
**Solução:** 
1. Verifique se a senha do MySQL é `root`
2. Edite `app/database.py` linha 17 se necessário

### Erro: "Unknown database 'gestao_estoque'"
**Solução:** Execute os scripts SQL:
```bash
mysql -u root -p < database/01_create_database.sql
mysql -u root -p < database/02_insert_data.sql
```

### Erro: "No module named 'mysql'"
**Solução:**
```bash
pip install mysql-connector-python tabulate
```

### Mais ajuda?
Consulte: `INSTRUCOES_PROFESSOR.md` ou `INSTALACAO.md`

---

## 📚 Documentação Adicional

- **[INSTRUCOES_PROFESSOR.md](INSTRUCOES_PROFESSOR.md)** - Guia completo de avaliação
- **[INSTALACAO.md](INSTALACAO.md)** - Instalação passo a passo
- **[COMO_ENTREGAR.md](COMO_ENTREGAR.md)** - Guia de entrega do projeto
- **[docs/manual_usuario.md](docs/manual_usuario.md)** - Manual do usuário final

---

## 🧪 Testado Em

- ✅ Windows 10/11
- ✅ Python 3.8, 3.9, 3.10, 3.11, 3.12
- ✅ MySQL 8.0+

---

## 📝 Licença

Este projeto foi desenvolvido para fins educacionais como parte da disciplina de Banco de Dados.

---

## 👨‍💻 Autor

**Desenvolvido por:** Natan  
**Disciplina:** Banco de Dados  
**Ano:** 2025

---

## 🤝 Como Contribuir (Para o Professor)

Se quiser testar funcionalidades específicas:

1. **Testar SQL Injection:**
   ```python
   # No menu, tente cadastrar produto com nome:
   '; DROP TABLE produtos; --
   ```

2. **Testar Triggers:**
   ```sql
   # Registre uma compra e veja o estoque aumentar automaticamente
   # Registre uma venda e veja o estoque diminuir
   ```

3. **Testar Integridade Referencial:**
   ```sql
   # Tente excluir uma categoria que tem produtos vinculados
   # O sistema deve bloquear a exclusão
   ```

---

## ⭐ Destaques do Projeto

- 🏆 **Código limpo e comentado**
- 🏆 **Documentação completa em português**
- 🏆 **Scripts de automação para facilitar avaliação**
- 🏆 **Interface amigável para demonstração**
- 🏆 **Segurança implementada corretamente**
- 🏆 **Todas as funcionalidades testadas e funcionando**

---

## 📞 Suporte

Para dúvidas sobre instalação ou execução:
1. Consulte `INSTRUCOES_PROFESSOR.md`
2. Verifique `INSTALACAO.md`
3. Leia a seção de "Solução de Problemas" acima

---

**🎉 Pronto para avaliar! Basta seguir as instruções de instalação acima.**

---

### 📌 Checklist Rápido para o Professor

- [ ] Python instalado
- [ ] MySQL instalado e rodando
- [ ] Executou `instalar_tudo.bat` (ou scripts SQL manualmente)
- [ ] Executou `iniciar.bat` (ou `python app/main.py`)
- [ ] Sistema abriu e conectou ao banco
- [ ] Testou operações CRUD
- [ ] Verificou proteção SQL Injection

**Tempo estimado de instalação e teste: 10-15 minutos**

```
┌─────────────┐
│ CATEGORIAS  │
├─────────────┤
│ id (PK)     │
│ nome        │
│ descricao   │
└──────┬──────┘
       │ 1
       │
       │ N
┌──────┴──────────┐      ┌──────────────┐
│   PRODUTOS      │      │ FORNECEDORES │
├─────────────────┤      ├──────────────┤
│ id (PK)         │  N   │ id (PK)      │
│ nome            │──────│ nome         │
│ descricao       │  1   │ cnpj (UK)    │
│ preco_custo     │      │ telefone     │
│ preco_venda     │      │ email        │
│ quantidade      │      │ endereco     │
│ estoque_minimo  │      └──────────────┘
│ categoria_id(FK)│
│ fornecedor_id(FK)│
└────┬─────┬──────┘
     │ 1   │ 1
     │     │
     │ N   │ N
     │     │
┌────┴─────────┐  ┌─────┴────────┐
│   COMPRAS    │  │    VENDAS    │
├──────────────┤  ├──────────────┤
│ id (PK)      │  │ id (PK)      │
│ produto_id(FK)│  │ produto_id(FK)│
│ quantidade   │  │ quantidade   │
│ preco_unit   │  │ preco_unit   │
│ data_compra  │  │ data_venda   │
│ fornecedor   │  │ cliente      │
└──────────────┘  └──────────────┘
```

### Conceitos Aplicados

#### 1. Chaves Primárias (Primary Key - PK)
- Todas as tabelas possuem `id` como chave primária
- Tipo: INT com AUTO_INCREMENT
- Garante unicidade de cada registro

#### 2. Chaves Estrangeiras (Foreign Key - FK)
- `produtos.categoria_id` → `categorias.id`
- `produtos.fornecedor_id` → `fornecedores.id`
- `compras.produto_id` → `produtos.id`
- `vendas.produto_id` → `produtos.id`
- Garantem integridade referencial

#### 3. Chaves Únicas (Unique Key - UK)
- `fornecedores.cnpj` → UNIQUE
- Evita cadastro duplicado de fornecedores

#### 4. Tipos de Dados Apropriados
- INT: IDs e quantidades
- VARCHAR: Textos variáveis (nomes, descrições)
- DECIMAL: Valores monetários (precisão)
- DATE: Datas de transações
- TEXT: Descrições longas

#### 5. Constraints (Restrições)
- NOT NULL: Campos obrigatórios
- AUTO_INCREMENT: Geração automática de IDs
- DEFAULT: Valores padrão (ex: quantidade = 0)
- CHECK: Validações (preços >= 0)
- ON DELETE CASCADE: Exclusão em cascata

## Estrutura do Projeto

```
PROJETOBD/
│
├── README.md                    # Documentação principal
├── database/
│   ├── 01_create_database.sql  # Criação do BD e tabelas
│   └── 02_insert_data.sql      # Inserção de dados iniciais
│
├── app/
│   ├── main.py                 # Aplicação principal CRUD
│   ├── database.py             # Conexão com banco de dados
│   └── requirements.txt        # Dependências Python
│
└── docs/
    └── manual_usuario.md       # Manual de uso da aplicação
```

## Tecnologias Utilizadas

- **Banco de Dados**: MySQL
- **Linguagem**: Python 3.x
- **Biblioteca**: mysql-connector-python (com proteção SQL Injection)
- **Interface**: Console (CLI)

## Como Executar

### 1. Criar o Banco de Dados
```bash
mysql -u root -p < database/01_create_database.sql
mysql -u root -p < database/02_insert_data.sql
```

### 2. Instalar Dependências Python
```bash
pip install -r app/requirements.txt
```

### 3. Executar a Aplicação
```bash
python app/main.py
```

## Funcionalidades CRUD

### Create (Criar)
- Cadastrar categorias
- Cadastrar fornecedores
- Cadastrar produtos
- Registrar compras
- Registrar vendas

### Read (Ler)
- Listar todas as entidades
- Buscar por ID
- Consultas personalizadas
- Relatórios de estoque

### Update (Atualizar)
- Atualizar dados de categorias
- Atualizar dados de fornecedores
- Atualizar dados de produtos
- Ajustar quantidades em estoque

### Delete (Apagar)
- Remover categorias (se não tiver produtos)
- Remover fornecedores (se não tiver produtos)
- Remover produtos (com confirmação)
- Remover registros de compras/vendas

## Proteção contra SQL Injection

A aplicação utiliza **prepared statements** (consultas parametrizadas) através do mysql-connector-python, garantindo que:

- Entradas do usuário são tratadas como dados, não como código SQL
- Proteção automática contra injeção maliciosa
- Validação de tipos de dados

Exemplo:
```python
# SEGURO ✓
cursor.execute("SELECT * FROM produtos WHERE id = %s", (produto_id,))

# INSEGURO ✗ (não utilizado)
cursor.execute(f"SELECT * FROM produtos WHERE id = {produto_id}")
```

## Autor

Projeto desenvolvido para a disciplina de Banco de Dados
