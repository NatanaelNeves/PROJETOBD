# Manual do Usuário
## Sistema de Gestão de Estoque

### 📋 Índice
1. [Instalação](#instalação)
2. [Configuração](#configuração)
3. [Como Usar](#como-usar)
4. [Funcionalidades](#funcionalidades)
5. [Dicas e Boas Práticas](#dicas)

---

## 🔧 Instalação

### Pré-requisitos
- MySQL Server 8.0 ou superior
- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Passo 1: Instalar MySQL
1. Baixe o MySQL em: https://dev.mysql.com/downloads/
2. Instale e anote a senha do usuário root
3. Inicie o servidor MySQL

### Passo 2: Criar o Banco de Dados
```bash
# No terminal/prompt, navegue até a pasta do projeto
cd C:\Users\Natan\PROJETOBD

# Execute o script de criação
mysql -u root -p < database/01_create_database.sql

# Execute o script de dados iniciais
mysql -u root -p < database/02_insert_data.sql
```

### Passo 3: Instalar Dependências Python
```bash
# Navegue até a pasta app
cd app

# Instale as dependências
pip install -r requirements.txt
```

---

## ⚙️ Configuração

### Configurar Conexão com Banco de Dados

Se você alterou as credenciais padrão do MySQL, edite o arquivo `app/database.py`:

```python
# Linha 17-21
def __init__(self, host: str = 'localhost', 
             database: str = 'gestao_estoque',
             user: str = 'root',              # Altere aqui
             password: str = ''):             # Altere aqui (sua senha)
```

---

## 🚀 Como Usar

### Iniciar o Sistema
```bash
# Na pasta app
python main.py
```

### Navegação
- Use os **números** para selecionar opções
- Digite **0** para voltar ao menu anterior
- Pressione **ENTER** para continuar após visualizar informações

---

## 📦 Funcionalidades

### 1️⃣ Gerenciar Categorias

#### Listar Categorias
- Exibe todas as categorias cadastradas
- Mostra: ID, Nome e Descrição

#### Cadastrar Categoria
1. Escolha opção `2`
2. Digite o nome da categoria
3. Digite a descrição (opcional)
4. Confirme

**Exemplo:**
```
Nome: Eletrônicos
Descrição: Produtos eletrônicos e acessórios
```

#### Atualizar Categoria
1. Escolha opção `3`
2. Digite o ID da categoria
3. Digite novos valores (ou ENTER para manter)
4. Confirme

#### Excluir Categoria
1. Escolha opção `4`
2. Digite o ID da categoria
3. Confirme com `S`

⚠️ **Atenção:** Não é possível excluir categorias com produtos vinculados!

---

### 2️⃣ Gerenciar Fornecedores

#### Cadastrar Fornecedor
Informações necessárias:
- **Nome** (obrigatório)
- **CNPJ** (obrigatório, formato: XX.XXX.XXX/XXXX-XX)
- Telefone
- Email
- Endereço completo
- Cidade/Estado/CEP

**Exemplo:**
```
Nome: Tech Solutions Ltda
CNPJ: 12.345.678/0001-90
Telefone: (11) 3456-7890
Email: vendas@techsolutions.com.br
```

#### Atualizar Fornecedor
- Permite atualizar nome, telefone e email
- Outros dados permanecem fixos após cadastro

---

### 3️⃣ Gerenciar Produtos

#### Cadastrar Produto
1. Visualize as categorias e fornecedores disponíveis
2. Preencha as informações:
   - Nome do produto
   - Descrição
   - Código de barras
   - Preço de custo
   - Preço de venda
   - Quantidade inicial
   - Estoque mínimo
   - ID da categoria
   - ID do fornecedor

**Exemplo:**
```
Nome: Mouse Wireless Logitech
Preço de custo: 35.00
Preço de venda: 59.90
Quantidade: 50
Estoque mínimo: 10
Categoria: 1 (Eletrônicos)
Fornecedor: 1 (Tech Solutions)
```

#### Atualizar Produto
- Permite alterar preços e quantidade
- Útil para ajustes e correções

#### Buscar Produto por Nome
- Digite parte do nome
- Sistema busca todos os produtos que contenham o termo
- Exibe informações completas

**Exemplo:**
```
Digite: mouse
Resultado: Mouse Wireless Logitech, Mouse Gamer RGB, etc.
```

---

### 4️⃣ Registrar Compra

Quando você compra produtos do fornecedor:

1. Selecione o produto (ID)
2. Digite a quantidade comprada
3. Digite o preço unitário pago
4. Informe número da nota fiscal
5. Informe nome do fornecedor

✅ **O estoque é atualizado automaticamente!**

**Exemplo:**
```
Produto: 1 (Mouse Wireless)
Quantidade: 50
Preço unitário: 35.00
Nota fiscal: NF-001234
Fornecedor: Tech Solutions Ltda

Resultado: +50 unidades no estoque
```

---

### 5️⃣ Registrar Venda

Quando você vende produtos:

1. Selecione o produto (ID)
2. Digite a quantidade vendida
3. Informe nome do cliente
4. Informe forma de pagamento

✅ **O estoque é atualizado automaticamente!**
⚠️ **Validação:** Sistema verifica se há estoque suficiente

**Exemplo:**
```
Produto: 1 (Mouse Wireless)
Quantidade: 5
Cliente: João Silva
Forma de pagamento: PIX

Resultado: -5 unidades no estoque
```

---

### 6️⃣ Relatórios

#### Produtos com Estoque Baixo
- Lista produtos abaixo do estoque mínimo
- Mostra quanto precisa comprar
- Exibe dados do fornecedor

#### Movimentação de Estoque
- Total de compras por produto
- Total de vendas por produto
- Estoque atual

#### Resumo por Categoria
- Quantidade de produtos por categoria
- Valor total em estoque (custo e venda)
- Visão geral do inventário

#### Histórico de Compras
- Últimas 20 compras realizadas
- Data, produto, quantidade e valores

#### Histórico de Vendas
- Últimas 20 vendas realizadas
- Data, produto, cliente e valores

---

## 💡 Dicas e Boas Práticas

### Gestão de Estoque
1. **Configure o estoque mínimo adequado** para cada produto
2. **Consulte regularmente** o relatório de estoque baixo
3. **Registre todas as movimentações** imediatamente
4. **Mantenha os preços atualizados** conforme o mercado

### Segurança
✅ **Sistema protegido contra SQL Injection**
- Todas as consultas usam prepared statements
- Dados do usuário são tratados como parâmetros, não como código SQL
- Validação automática de tipos de dados

### Backup
📌 **Importante:** Faça backup regular do banco de dados!

```bash
# Comando para backup
mysqldump -u root -p gestao_estoque > backup_estoque.sql

# Comando para restaurar
mysql -u root -p gestao_estoque < backup_estoque.sql
```

### Performance
- Use a **busca por nome** para encontrar produtos rapidamente
- Consulte os **relatórios** para análises gerenciais
- Mantenha o banco de dados organizado (exclua dados antigos desnecessários)

---

## ❓ Solução de Problemas

### Erro: "Não foi possível conectar ao banco de dados"
**Solução:**
1. Verifique se o MySQL está rodando
2. Confirme usuário e senha no arquivo `database.py`
3. Teste a conexão manualmente: `mysql -u root -p`

### Erro: "Tabela não existe"
**Solução:**
1. Execute novamente: `database/01_create_database.sql`
2. Verifique se está usando o banco correto: `USE gestao_estoque;`

### Erro: "Estoque insuficiente"
**Solução:**
- Verifique o estoque atual do produto
- Registre uma compra antes de vender
- Use a opção de atualizar produto para ajustar quantidade

### Erro: "Não pode excluir categoria/fornecedor"
**Solução:**
- Primeiro remova ou mova os produtos vinculados
- Depois exclua a categoria/fornecedor

---

## 📞 Suporte

Para dúvidas e sugestões sobre o sistema:
- Consulte a documentação em `README.md`
- Verifique os scripts SQL em `database/`

---

## 📄 Licença

Sistema desenvolvido para fins educacionais - Projeto de Banco de Dados.

**Versão:** 1.0  
**Data:** 2024