# 🚀 Como Subir o Projeto para o GitHub

## Guia Completo para Entregar via GitHub

---

## 📋 Pré-requisitos

1. **Criar conta no GitHub**
   - Acesse: https://github.com/signup
   - Crie sua conta gratuitamente

2. **Instalar Git no Windows**
   - Baixe: https://git-scm.com/download/win
   - Instale com as opções padrão

3. **Verificar instalação**
   ```bash
   git --version
   ```

---

## 🎯 Passo a Passo Completo

### PASSO 1: Criar Repositório no GitHub

1. **Faça login** no GitHub
2. Clique no **"+"** no canto superior direito
3. Selecione **"New repository"**
4. Preencha:
   - **Repository name:** `sistema-gestao-estoque`
   - **Description:** `Sistema de Gestão de Estoque - Projeto BD`
   - **Public** (para o professor acessar)
   - ✅ Marque: **Add a README file** (depois vamos substituir)
5. Clique em **"Create repository"**

### PASSO 2: Preparar o Projeto Localmente

Abra o **Git Bash** ou **Prompt de Comando** na pasta do projeto:

```bash
# Navegue até a pasta
cd C:\Users\Natan\PROJETOBD

# Inicialize o Git
git init

# Configure seu nome e email (apenas primeira vez)
git config --global user.name "Seu Nome"
git config --global user.email "seu@email.com"
```

### PASSO 3: Criar arquivo .gitignore

Crie um arquivo `.gitignore` na raiz do projeto:

```bash
# Copie o conteúdo abaixo para .gitignore
```

**Conteúdo do `.gitignore`:**
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
.venv

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
desktop.ini

# Logs
*.log

# Databases
*.sql.backup
*.db
```

### PASSO 4: Adicionar Arquivos ao Git

```bash
# Adicione todos os arquivos
git add .

# Faça o primeiro commit
git commit -m "🎉 Projeto inicial - Sistema de Gestão de Estoque"
```

### PASSO 5: Conectar ao GitHub

No GitHub, copie a URL do seu repositório (exemplo: `https://github.com/SEU_USUARIO/sistema-gestao-estoque.git`)

```bash
# Conecte ao repositório remoto
git remote add origin https://github.com/SEU_USUARIO/sistema-gestao-estoque.git

# Envie os arquivos
git branch -M main
git push -u origin main
```

**Se pedir login:**
- Use seu **username** do GitHub
- **Senha:** Use um **Personal Access Token** (veja como criar abaixo)

---

## 🔑 Como Criar Personal Access Token

O GitHub não aceita mais senha comum. Você precisa criar um token:

1. GitHub → **Settings** (seu perfil)
2. **Developer settings** (no final da barra lateral)
3. **Personal access tokens** → **Tokens (classic)**
4. **Generate new token** → **Generate new token (classic)**
5. Dê um nome: `ProjetoBD`
6. Marque: **repo** (todas as opções)
7. **Generate token**
8. **COPIE O TOKEN** (você não verá novamente!)
9. Use esse token como senha ao fazer `git push`

---

## ✅ Verificar se Funcionou

1. Acesse: `https://github.com/SEU_USUARIO/sistema-gestao-estoque`
2. Você deve ver todos os arquivos do projeto
3. O README.md será exibido na página inicial

---

## 📧 Enviar para o Professor

Depois de subir, envie para o professor:

### Opção 1: Email

```
Assunto: Entrega Projeto BD - Sistema de Gestão de Estoque

Prezado Professor,

Segue o link do projeto de Banco de Dados:

🔗 https://github.com/SEU_USUARIO/sistema-gestao-estoque

Instruções de instalação e execução estão no README.md

Atenciosamente,
[Seu Nome]
```

### Opção 2: Via Plataforma do Curso

Cole apenas o link:
```
https://github.com/SEU_USUARIO/sistema-gestao-estoque
```

---

## 📝 Atualizações Futuras

Se você modificar algo no projeto:

```bash
# Adicionar mudanças
git add .

# Fazer commit com mensagem descritiva
git commit -m "Descrição da mudança"

# Enviar para GitHub
git push
```

---

## 🎨 Melhorar o README (Opcional)

No GitHub, edite o arquivo `README.md` e substitua pela URL correta:

**Linha 18 do README.md:**
```markdown
# Antes:
git clone https://github.com/SEU_USUARIO/sistema-gestao-estoque.git

# Depois (com sua URL real):
git clone https://github.com/natan/sistema-gestao-estoque.git
```

---

## 🌟 Dicas Extras

### 1. Tornar o Projeto Visualmente Atraente

O README.md já tem badges e formatação! O GitHub vai renderizar automaticamente:
- ✅ Badges coloridos
- ✅ Tabelas formatadas
- ✅ Código destacado
- ✅ Emojis

### 2. Adicionar Screenshot (Opcional)

Se quiser adicionar prints da aplicação:

1. Tire screenshots da aplicação
2. Salve em: `docs/screenshots/`
3. No README.md, adicione:
   ```markdown
   ![Screenshot](docs/screenshots/menu.png)
   ```

### 3. Adicionar Topics no GitHub

No repositório:
1. Clique em "⚙️" ao lado de "About"
2. Adicione topics:
   - `python`
   - `mysql`
   - `crud`
   - `database`
   - `stock-management`

---

## ❓ Problemas Comuns

### "Permission denied (publickey)"
**Solução:** Use HTTPS em vez de SSH:
```bash
git remote set-url origin https://github.com/SEU_USUARIO/sistema-gestao-estoque.git
```

### "Authentication failed"
**Solução:** Use Personal Access Token em vez de senha

### "fatal: remote origin already exists"
**Solução:**
```bash
git remote remove origin
git remote add origin https://github.com/SEU_USUARIO/sistema-gestao-estoque.git
```

### Arquivos muito grandes
**Solução:** GitHub tem limite de 100MB por arquivo. Se tiver backups de banco, adicione ao `.gitignore`

---

## 📊 Checklist Final

Antes de enviar o link ao professor:

- [ ] Repositório está **público**
- [ ] README.md está aparecendo corretamente
- [ ] Todos os arquivos estão no repositório
- [ ] Testou clonar em outra pasta para verificar
- [ ] URL do repositório está correta
- [ ] Descrição do repositório está preenchida

---

## 🎯 Comandos Resumidos

```bash
# 1. Primeira vez (na pasta do projeto)
cd C:\Users\Natan\PROJETOBD
git init
git add .
git commit -m "🎉 Projeto inicial"
git remote add origin https://github.com/SEU_USUARIO/sistema-gestao-estoque.git
git push -u origin main

# 2. Para atualizações futuras
git add .
git commit -m "Descrição da mudança"
git push
```

---

## 🔗 Links Úteis

- **Criar conta GitHub:** https://github.com/signup
- **Download Git:** https://git-scm.com/download/win
- **Guia Git em Português:** https://git-scm.com/book/pt-br/v2
- **Markdown Guide:** https://www.markdownguide.org/

---

## ✅ Resultado Final

Após seguir todos os passos, você terá:

1. ✅ Projeto no GitHub
2. ✅ README bonito e profissional
3. ✅ Instruções claras para o professor
4. ✅ Link para compartilhar
5. ✅ Versionamento completo do código

**Seu professor poderá:**
- Ver todo o código online
- Baixar facilmente com um comando
- Seguir as instruções do README
- Avaliar a organização do projeto

---

**🚀 Agora é só seguir os passos e compartilhar o link com o professor!**