"""
Sistema de Gestão de Estoque - CRUD Completo
Aplicação com proteção contra SQL Injection usando Prepared Statements
Autor: Projeto de Banco de Dados
"""

import os
import sys
from datetime import date
from typing import Optional, List
from tabulate import tabulate
from database import Database, get_database_connection

class EstoqueSystem:
    """Classe principal do sistema de gestão de estoque"""
    
    def __init__(self):
        """Inicializa o sistema"""
        self.db = None
        self.running = True
    
    def clear_screen(self):
        """Limpa a tela do console"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def pause(self):
        """Pausa a execução aguardando input do usuário"""
        input("\n📌 Pressione ENTER para continuar...")
    
    def show_header(self, title: str):
        """Exibe cabeçalho formatado"""
        self.clear_screen()
        print("=" * 70)
        print(f"  {title.upper()}")
        print("=" * 70)
        print()
    
    def connect_database(self) -> bool:
        """Conecta ao banco de dados"""
        print("🔌 Conectando ao banco de dados...")
        self.db = get_database_connection()
        
        if self.db:
            print("✅ Conexão estabelecida com sucesso!")
            return True
        else:
            print("❌ Falha ao conectar ao banco de dados!")
            print("⚠️  Verifique se o MySQL está rodando e as credenciais estão corretas.")
            return False
    
    # ==================== MENU PRINCIPAL ====================
    
    def show_main_menu(self):
        """Exibe menu principal"""
        self.show_header("Sistema de Gestão de Estoque")
        print("1️⃣  - Gerenciar Categorias")
        print("2️⃣  - Gerenciar Fornecedores")
        print("3️⃣  - Gerenciar Produtos")
        print("4️⃣  - Registrar Compra")
        print("5️⃣  - Registrar Venda")
        print("6️⃣  - Relatórios")
        print("0️⃣  - Sair")
        print()
    
    def main_menu(self):
        """Loop do menu principal"""
        while self.running:
            self.show_main_menu()
            choice = input("👉 Escolha uma opção: ").strip()
            
            if choice == '1':
                self.menu_categorias()
            elif choice == '2':
                self.menu_fornecedores()
            elif choice == '3':
                self.menu_produtos()
            elif choice == '4':
                self.registrar_compra()
            elif choice == '5':
                self.registrar_venda()
            elif choice == '6':
                self.menu_relatorios()
            elif choice == '0':
                self.sair()
            else:
                print("❌ Opção inválida!")
                self.pause()
    
    # ==================== CRUD CATEGORIAS ====================
    
    def menu_categorias(self):
        """Menu de gerenciamento de categorias"""
        while True:
            self.show_header("Gerenciar Categorias")
            print("1 - Listar Categorias")
            print("2 - Cadastrar Categoria")
            print("3 - Atualizar Categoria")
            print("4 - Excluir Categoria")
            print("0 - Voltar")
            print()
            
            choice = input("👉 Escolha uma opção: ").strip()
            
            if choice == '1':
                self.listar_categorias()
            elif choice == '2':
                self.cadastrar_categoria()
            elif choice == '3':
                self.atualizar_categoria()
            elif choice == '4':
                self.excluir_categoria()
            elif choice == '0':
                break
            else:
                print("❌ Opção inválida!")
                self.pause()
    
    def listar_categorias(self):
        """Lista todas as categorias - READ"""
        self.show_header("Lista de Categorias")
        
        query = "SELECT id, nome, descricao FROM categorias ORDER BY nome"
        categorias = self.db.fetch_all(query)
        
        if categorias:
            table_data = [[c['id'], c['nome'], c['descricao'][:50] if c['descricao'] else ''] 
                         for c in categorias]
            print(tabulate(table_data, headers=['ID', 'Nome', 'Descrição'], tablefmt='grid'))
        else:
            print("📭 Nenhuma categoria cadastrada.")
        
        self.pause()
    
    def cadastrar_categoria(self):
        """Cadastra nova categoria - CREATE"""
        self.show_header("Cadastrar Categoria")
        
        nome = input("📝 Nome da categoria: ").strip()
        descricao = input("📝 Descrição: ").strip()
        
        if not nome:
            print("❌ Nome é obrigatório!")
            self.pause()
            return
        
        # Prepared statement para prevenir SQL Injection
        query = "INSERT INTO categorias (nome, descricao) VALUES (%s, %s)"
        params = (nome, descricao)
        
        if self.db.execute_query(query, params):
            print(f"✅ Categoria '{nome}' cadastrada com sucesso!")
        else:
            print("❌ Erro ao cadastrar categoria!")
        
        self.pause()
    
    def atualizar_categoria(self):
        """Atualiza categoria existente - UPDATE"""
        self.show_header("Atualizar Categoria")
        self.listar_categorias()
        
        try:
            categoria_id = int(input("\n🔑 ID da categoria: "))
        except ValueError:
            print("❌ ID inválido!")
            self.pause()
            return
        
        # Busca categoria - prepared statement
        query = "SELECT * FROM categorias WHERE id = %s"
        categoria = self.db.fetch_one(query, (categoria_id,))
        
        if not categoria:
            print("❌ Categoria não encontrada!")
            self.pause()
            return
        
        print(f"\n📋 Categoria atual: {categoria['nome']}")
        nome = input("📝 Novo nome (Enter para manter): ").strip()
        descricao = input("📝 Nova descrição (Enter para manter): ").strip()
        
        nome = nome if nome else categoria['nome']
        descricao = descricao if descricao else categoria['descricao']
        
        # Update com prepared statement
        query = "UPDATE categorias SET nome = %s, descricao = %s WHERE id = %s"
        params = (nome, descricao, categoria_id)
        
        if self.db.execute_query(query, params):
            print("✅ Categoria atualizada com sucesso!")
        else:
            print("❌ Erro ao atualizar categoria!")
        
        self.pause()
    
    def excluir_categoria(self):
        """Exclui categoria - DELETE"""
        self.show_header("Excluir Categoria")
        self.listar_categorias()
        
        try:
            categoria_id = int(input("\n🔑 ID da categoria: "))
        except ValueError:
            print("❌ ID inválido!")
            self.pause()
            return
        
        confirma = input("⚠️  Confirma exclusão? (S/N): ").strip().upper()
        
        if confirma == 'S':
            # Delete com prepared statement
            query = "DELETE FROM categorias WHERE id = %s"
            
            if self.db.execute_query(query, (categoria_id,)):
                print("✅ Categoria excluída com sucesso!")
            else:
                print("❌ Erro ao excluir! Pode haver produtos vinculados a esta categoria.")
        
        self.pause()
    
    # ==================== CRUD FORNECEDORES ====================
    
    def menu_fornecedores(self):
        """Menu de gerenciamento de fornecedores"""
        while True:
            self.show_header("Gerenciar Fornecedores")
            print("1 - Listar Fornecedores")
            print("2 - Cadastrar Fornecedor")
            print("3 - Atualizar Fornecedor")
            print("4 - Excluir Fornecedor")
            print("0 - Voltar")
            print()
            
            choice = input("👉 Escolha uma opção: ").strip()
            
            if choice == '1':
                self.listar_fornecedores()
            elif choice == '2':
                self.cadastrar_fornecedor()
            elif choice == '3':
                self.atualizar_fornecedor()
            elif choice == '4':
                self.excluir_fornecedor()
            elif choice == '0':
                break
            else:
                print("❌ Opção inválida!")
                self.pause()
    
    def listar_fornecedores(self):
        """Lista todos os fornecedores - READ"""
        self.show_header("Lista de Fornecedores")
        
        query = """
            SELECT id, nome, cnpj, telefone, email, cidade, estado 
            FROM fornecedores 
            ORDER BY nome
        """
        fornecedores = self.db.fetch_all(query)
        
        if fornecedores:
            table_data = [[f['id'], f['nome'], f['cnpj'], f['telefone'], 
                          f'{f["cidade"]}/{f["estado"]}'] for f in fornecedores]
            print(tabulate(table_data, headers=['ID', 'Nome', 'CNPJ', 'Telefone', 'Cidade/UF'], 
                          tablefmt='grid'))
        else:
            print("📭 Nenhum fornecedor cadastrado.")
        
        self.pause()
    
    def cadastrar_fornecedor(self):
        """Cadastra novo fornecedor - CREATE"""
        self.show_header("Cadastrar Fornecedor")
        
        nome = input("📝 Nome: ").strip()
        cnpj = input("📝 CNPJ (XX.XXX.XXX/XXXX-XX): ").strip()
        telefone = input("📝 Telefone: ").strip()
        email = input("📝 Email: ").strip()
        endereco = input("📝 Endereço: ").strip()
        cidade = input("📝 Cidade: ").strip()
        estado = input("📝 Estado (UF): ").strip().upper()
        cep = input("📝 CEP: ").strip()
        
        if not nome or not cnpj:
            print("❌ Nome e CNPJ são obrigatórios!")
            self.pause()
            return
        
        # Prepared statement
        query = """
            INSERT INTO fornecedores 
            (nome, cnpj, telefone, email, endereco, cidade, estado, cep) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        params = (nome, cnpj, telefone, email, endereco, cidade, estado, cep)
        
        if self.db.execute_query(query, params):
            print(f"✅ Fornecedor '{nome}' cadastrado com sucesso!")
        else:
            print("❌ Erro ao cadastrar fornecedor! Verifique se o CNPJ já existe.")
        
        self.pause()
    
    def atualizar_fornecedor(self):
        """Atualiza fornecedor - UPDATE"""
        self.show_header("Atualizar Fornecedor")
        self.listar_fornecedores()
        
        try:
            fornecedor_id = int(input("\n🔑 ID do fornecedor: "))
        except ValueError:
            print("❌ ID inválido!")
            self.pause()
            return
        
        query = "SELECT * FROM fornecedores WHERE id = %s"
        fornecedor = self.db.fetch_one(query, (fornecedor_id,))
        
        if not fornecedor:
            print("❌ Fornecedor não encontrado!")
            self.pause()
            return
        
        print(f"\n📋 Fornecedor: {fornecedor['nome']}")
        print("💡 Deixe em branco para manter o valor atual\n")
        
        nome = input(f"Nome [{fornecedor['nome']}]: ").strip() or fornecedor['nome']
        telefone = input(f"Telefone [{fornecedor['telefone']}]: ").strip() or fornecedor['telefone']
        email = input(f"Email [{fornecedor['email']}]: ").strip() or fornecedor['email']
        
        query = """
            UPDATE fornecedores 
            SET nome = %s, telefone = %s, email = %s 
            WHERE id = %s
        """
        params = (nome, telefone, email, fornecedor_id)
        
        if self.db.execute_query(query, params):
            print("✅ Fornecedor atualizado com sucesso!")
        else:
            print("❌ Erro ao atualizar fornecedor!")
        
        self.pause()
    
    def excluir_fornecedor(self):
        """Exclui fornecedor - DELETE"""
        self.show_header("Excluir Fornecedor")
        self.listar_fornecedores()
        
        try:
            fornecedor_id = int(input("\n🔑 ID do fornecedor: "))
        except ValueError:
            print("❌ ID inválido!")
            self.pause()
            return
        
        confirma = input("⚠️  Confirma exclusão? (S/N): ").strip().upper()
        
        if confirma == 'S':
            query = "DELETE FROM fornecedores WHERE id = %s"
            
            if self.db.execute_query(query, (fornecedor_id,)):
                print("✅ Fornecedor excluído com sucesso!")
            else:
                print("❌ Erro ao excluir! Pode haver produtos vinculados a este fornecedor.")
        
        self.pause()
    
    # ==================== CRUD PRODUTOS ====================
    
    def menu_produtos(self):
        """Menu de gerenciamento de produtos"""
        while True:
            self.show_header("Gerenciar Produtos")
            print("1 - Listar Produtos")
            print("2 - Cadastrar Produto")
            print("3 - Atualizar Produto")
            print("4 - Excluir Produto")
            print("5 - Buscar Produto por Nome")
            print("0 - Voltar")
            print()
            
            choice = input("👉 Escolha uma opção: ").strip()
            
            if choice == '1':
                self.listar_produtos()
            elif choice == '2':
                self.cadastrar_produto()
            elif choice == '3':
                self.atualizar_produto()
            elif choice == '4':
                self.excluir_produto()
            elif choice == '5':
                self.buscar_produto()
            elif choice == '0':
                break
            else:
                print("❌ Opção inválida!")
                self.pause()
    
    def listar_produtos(self):
        """Lista todos os produtos - READ"""
        self.show_header("Lista de Produtos")
        
        query = """
            SELECT p.id, p.nome, p.quantidade, p.preco_venda, 
                   c.nome as categoria, f.nome as fornecedor
            FROM produtos p
            INNER JOIN categorias c ON p.categoria_id = c.id
            INNER JOIN fornecedores f ON p.fornecedor_id = f.id
            ORDER BY p.nome
        """
        produtos = self.db.fetch_all(query)
        
        if produtos:
            table_data = [[p['id'], p['nome'][:30], p['quantidade'], 
                          f"R$ {p['preco_venda']:.2f}", 
                          p['categoria'], p['fornecedor'][:20]] for p in produtos]
            print(tabulate(table_data, 
                          headers=['ID', 'Nome', 'Qtd', 'Preço', 'Categoria', 'Fornecedor'], 
                          tablefmt='grid'))
        else:
            print("📭 Nenhum produto cadastrado.")
        
        self.pause()
    
    def cadastrar_produto(self):
        """Cadastra novo produto - CREATE"""
        self.show_header("Cadastrar Produto")
        
        # Listar categorias disponíveis
        print("📂 Categorias disponíveis:")
        categorias = self.db.fetch_all("SELECT id, nome FROM categorias")
        for cat in categorias:
            print(f"  {cat['id']} - {cat['nome']}")
        
        print("\n🏢 Fornecedores disponíveis:")
        fornecedores = self.db.fetch_all("SELECT id, nome FROM fornecedores")
        for forn in fornecedores:
            print(f"  {forn['id']} - {forn['nome']}")
        
        print()
        nome = input("📝 Nome do produto: ").strip()
        descricao = input("📝 Descrição: ").strip()
        codigo_barras = input("📝 Código de barras: ").strip()
        
        try:
            preco_custo = float(input("💰 Preço de custo: "))
            preco_venda = float(input("💰 Preço de venda: "))
            quantidade = int(input("📦 Quantidade inicial: "))
            estoque_minimo = int(input("📊 Estoque mínimo: "))
            categoria_id = int(input("🔑 ID da categoria: "))
            fornecedor_id = int(input("🔑 ID do fornecedor: "))
        except ValueError:
            print("❌ Valores numéricos inválidos!")
            self.pause()
            return
        
        if not nome:
            print("❌ Nome é obrigatório!")
            self.pause()
            return
        
        # Prepared statement
        query = """
            INSERT INTO produtos 
            (nome, descricao, codigo_barras, preco_custo, preco_venda, 
             quantidade, estoque_minimo, categoria_id, fornecedor_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        params = (nome, descricao, codigo_barras, preco_custo, preco_venda, 
                 quantidade, estoque_minimo, categoria_id, fornecedor_id)
        
        if self.db.execute_query(query, params):
            print(f"✅ Produto '{nome}' cadastrado com sucesso!")
        else:
            print("❌ Erro ao cadastrar produto!")
        
        self.pause()
    
    def atualizar_produto(self):
        """Atualiza produto - UPDATE"""
        self.show_header("Atualizar Produto")
        self.listar_produtos()
        
        try:
            produto_id = int(input("\n🔑 ID do produto: "))
        except ValueError:
            print("❌ ID inválido!")
            self.pause()
            return
        
        query = "SELECT * FROM produtos WHERE id = %s"
        produto = self.db.fetch_one(query, (produto_id,))
        
        if not produto:
            print("❌ Produto não encontrado!")
            self.pause()
            return
        
        print(f"\n📋 Produto: {produto['nome']}")
        print("💡 Deixe em branco para manter o valor atual\n")
        
        try:
            preco_custo_input = input(f"Preço custo [R$ {produto['preco_custo']}]: ").strip()
            preco_venda_input = input(f"Preço venda [R$ {produto['preco_venda']}]: ").strip()
            quantidade_input = input(f"Quantidade [{produto['quantidade']}]: ").strip()
            
            preco_custo = float(preco_custo_input) if preco_custo_input else produto['preco_custo']
            preco_venda = float(preco_venda_input) if preco_venda_input else produto['preco_venda']
            quantidade = int(quantidade_input) if quantidade_input else produto['quantidade']
        except ValueError:
            print("❌ Valores inválidos!")
            self.pause()
            return
        
        query = """
            UPDATE produtos 
            SET preco_custo = %s, preco_venda = %s, quantidade = %s
            WHERE id = %s
        """
        params = (preco_custo, preco_venda, quantidade, produto_id)
        
        if self.db.execute_query(query, params):
            print("✅ Produto atualizado com sucesso!")
        else:
            print("❌ Erro ao atualizar produto!")
        
        self.pause()
    
    def excluir_produto(self):
        """Exclui produto - DELETE"""
        self.show_header("Excluir Produto")
        self.listar_produtos()
        
        try:
            produto_id = int(input("\n🔑 ID do produto: "))
        except ValueError:
            print("❌ ID inválido!")
            self.pause()
            return
        
        confirma = input("⚠️  Confirma exclusão? (S/N): ").strip().upper()
        
        if confirma == 'S':
            query = "DELETE FROM produtos WHERE id = %s"
            
            if self.db.execute_query(query, (produto_id,)):
                print("✅ Produto excluído com sucesso!")
            else:
                print("❌ Erro ao excluir! Pode haver movimentações vinculadas.")
        
        self.pause()
    
    def buscar_produto(self):
        """Busca produto por nome - READ com filtro"""
        self.show_header("Buscar Produto")
        
        termo = input("🔍 Digite o nome do produto: ").strip()
        
        # Prepared statement com LIKE - proteção contra SQL Injection
        query = """
            SELECT p.id, p.nome, p.descricao, p.quantidade, p.preco_venda, 
                   c.nome as categoria, f.nome as fornecedor
            FROM produtos p
            INNER JOIN categorias c ON p.categoria_id = c.id
            INNER JOIN fornecedores f ON p.fornecedor_id = f.id
            WHERE p.nome LIKE %s
            ORDER BY p.nome
        """
        # Adiciona % para busca parcial
        produtos = self.db.fetch_all(query, (f'%{termo}%',))
        
        if produtos:
            for p in produtos:
                print(f"\n{'='*60}")
                print(f"ID: {p['id']}")
                print(f"Nome: {p['nome']}")
                print(f"Descrição: {p['descricao']}")
                print(f"Quantidade: {p['quantidade']}")
                print(f"Preço: R$ {p['preco_venda']:.2f}")
                print(f"Categoria: {p['categoria']}")
                print(f"Fornecedor: {p['fornecedor']}")
        else:
            print(f"📭 Nenhum produto encontrado com '{termo}'")
        
        self.pause()
    
    # ==================== COMPRAS ====================
    
    def registrar_compra(self):
        """Registra uma compra - CREATE"""
        self.show_header("Registrar Compra")
        self.listar_produtos()
        
        try:
            produto_id = int(input("\n🔑 ID do produto: "))
            quantidade = int(input("📦 Quantidade: "))
            preco_unitario = float(input("💰 Preço unitário: "))
        except ValueError:
            print("❌ Valores inválidos!")
            self.pause()
            return
        
        # Verifica se produto existe
        query = "SELECT nome FROM produtos WHERE id = %s"
        produto = self.db.fetch_one(query, (produto_id,))
        
        if not produto:
            print("❌ Produto não encontrado!")
            self.pause()
            return
        
        numero_nota = input("📄 Número da nota fiscal: ").strip()
        fornecedor_nome = input("🏢 Nome do fornecedor: ").strip()
        valor_total = quantidade * preco_unitario
        
        # Prepared statement
        query = """
            INSERT INTO compras 
            (produto_id, quantidade, preco_unitario, valor_total, numero_nota, fornecedor_nome)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        params = (produto_id, quantidade, preco_unitario, valor_total, numero_nota, fornecedor_nome)
        
        if self.db.execute_query(query, params):
            print(f"\n✅ Compra registrada com sucesso!")
            print(f"📦 Produto: {produto['nome']}")
            print(f"📊 Quantidade: {quantidade}")
            print(f"💰 Valor total: R$ {valor_total:.2f}")
            print(f"ℹ️  O estoque foi atualizado automaticamente!")
        else:
            print("❌ Erro ao registrar compra!")
        
        self.pause()
    
    # ==================== VENDAS ====================
    
    def registrar_venda(self):
        """Registra uma venda - CREATE"""
        self.show_header("Registrar Venda")
        self.listar_produtos()
        
        try:
            produto_id = int(input("\n🔑 ID do produto: "))
            quantidade = int(input("📦 Quantidade: "))
        except ValueError:
            print("❌ Valores inválidos!")
            self.pause()
            return
        
        # Verifica produto e estoque
        query = "SELECT nome, quantidade, preco_venda FROM produtos WHERE id = %s"
        produto = self.db.fetch_one(query, (produto_id,))
        
        if not produto:
            print("❌ Produto não encontrado!")
            self.pause()
            return
        
        if produto['quantidade'] < quantidade:
            print(f"❌ Estoque insuficiente! Disponível: {produto['quantidade']}")
            self.pause()
            return
        
        preco_unitario = produto['preco_venda']
        cliente_nome = input("👤 Nome do cliente: ").strip()
        forma_pagamento = input("💳 Forma de pagamento: ").strip()
        valor_total = quantidade * preco_unitario
        
        # Prepared statement
        query = """
            INSERT INTO vendas 
            (produto_id, quantidade, preco_unitario, valor_total, cliente_nome, forma_pagamento)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        params = (produto_id, quantidade, preco_unitario, valor_total, cliente_nome, forma_pagamento)
        
        if self.db.execute_query(query, params):
            print(f"\n✅ Venda registrada com sucesso!")
            print(f"📦 Produto: {produto['nome']}")
            print(f"📊 Quantidade: {quantidade}")
            print(f"💰 Valor total: R$ {valor_total:.2f}")
            print(f"ℹ️  O estoque foi atualizado automaticamente!")
        else:
            print("❌ Erro ao registrar venda!")
        
        self.pause()
    
    # ==================== RELATÓRIOS ====================
    
    def menu_relatorios(self):
        """Menu de relatórios"""
        while True:
            self.show_header("Relatórios")
            print("1 - Produtos com Estoque Baixo")
            print("2 - Movimentação de Estoque")
            print("3 - Resumo por Categoria")
            print("4 - Histórico de Compras")
            print("5 - Histórico de Vendas")
            print("0 - Voltar")
            print()
            
            choice = input("👉 Escolha uma opção: ").strip()
            
            if choice == '1':
                self.relatorio_estoque_baixo()
            elif choice == '2':
                self.relatorio_movimentacao()
            elif choice == '3':
                self.relatorio_por_categoria()
            elif choice == '4':
                self.relatorio_compras()
            elif choice == '5':
                self.relatorio_vendas()
            elif choice == '0':
                break
            else:
                print("❌ Opção inválida!")
                self.pause()
    
    def relatorio_estoque_baixo(self):
        """Relatório de produtos com estoque baixo"""
        self.show_header("Produtos com Estoque Baixo")
        
        query = "SELECT * FROM vw_produtos_estoque_baixo"
        produtos = self.db.fetch_all(query)
        
        if produtos:
            table_data = [[p['id'], p['nome'][:30], p['estoque_atual'], 
                          p['estoque_minimo'], p['quantidade_comprar'],
                          p['fornecedor'][:20]] for p in produtos]
            print(tabulate(table_data, 
                          headers=['ID', 'Produto', 'Estoque', 'Mínimo', 'Comprar', 'Fornecedor'],
                          tablefmt='grid'))
        else:
            print("✅ Todos os produtos estão com estoque adequado!")
        
        self.pause()
    
    def relatorio_movimentacao(self):
        """Relatório de movimentação de estoque"""
        self.show_header("Movimentação de Estoque")
        
        query = "SELECT * FROM vw_movimentacao_estoque"
        movimentacoes = self.db.fetch_all(query)
        
        if movimentacoes:
            table_data = [[m['produto_id'], m['produto'][:30], m['total_compras'],
                          m['total_vendas'], m['estoque_atual']] for m in movimentacoes]
            print(tabulate(table_data,
                          headers=['ID', 'Produto', 'Compras', 'Vendas', 'Estoque'],
                          tablefmt='grid'))
        else:
            print("📭 Sem movimentações registradas.")
        
        self.pause()
    
    def relatorio_por_categoria(self):
        """Relatório resumido por categoria"""
        self.show_header("Resumo por Categoria")
        
        query = """
            SELECT 
                c.nome AS categoria,
                COUNT(p.id) AS total_produtos,
                SUM(p.quantidade) AS quantidade_total,
                SUM(p.quantidade * p.preco_custo) AS valor_custo,
                SUM(p.quantidade * p.preco_venda) AS valor_venda
            FROM categorias c
            LEFT JOIN produtos p ON c.id = p.categoria_id
            GROUP BY c.id, c.nome
            ORDER BY c.nome
        """
        categorias = self.db.fetch_all(query)
        
        if categorias:
            table_data = [[c['categoria'], c['total_produtos'], c['quantidade_total'],
                          f"R$ {c['valor_custo']:.2f}" if c['valor_custo'] else 'R$ 0.00',
                          f"R$ {c['valor_venda']:.2f}" if c['valor_venda'] else 'R$ 0.00'] 
                         for c in categorias]
            print(tabulate(table_data,
                          headers=['Categoria', 'Produtos', 'Qtd Total', 'Valor Custo', 'Valor Venda'],
                          tablefmt='grid'))
        else:
            print("📭 Sem dados para exibir.")
        
        self.pause()
    
    def relatorio_compras(self):
        """Histórico de compras"""
        self.show_header("Histórico de Compras")
        
        query = """
            SELECT c.id, p.nome as produto, c.quantidade, c.preco_unitario,
                   c.valor_total, c.data_compra, c.fornecedor_nome
            FROM compras c
            INNER JOIN produtos p ON c.produto_id = p.id
            ORDER BY c.data_compra DESC
            LIMIT 20
        """
        compras = self.db.fetch_all(query)
        
        if compras:
            table_data = [[c['id'], c['produto'][:25], c['quantidade'],
                          f"R$ {c['preco_unitario']:.2f}",
                          f"R$ {c['valor_total']:.2f}",
                          c['data_compra']] for c in compras]
            print(tabulate(table_data,
                          headers=['ID', 'Produto', 'Qtd', 'Preço Unit.', 'Total', 'Data'],
                          tablefmt='grid'))
        else:
            print("📭 Nenhuma compra registrada.")
        
        self.pause()
    
    def relatorio_vendas(self):
        """Histórico de vendas"""
        self.show_header("Histórico de Vendas")
        
        query = """
            SELECT v.id, p.nome as produto, v.quantidade, v.preco_unitario,
                   v.valor_total, v.data_venda, v.cliente_nome
            FROM vendas v
            INNER JOIN produtos p ON v.produto_id = p.id
            ORDER BY v.data_venda DESC
            LIMIT 20
        """
        vendas = self.db.fetch_all(query)
        
        if vendas:
            table_data = [[v['id'], v['produto'][:25], v['quantidade'],
                          f"R$ {v['preco_unitario']:.2f}",
                          f"R$ {v['valor_total']:.2f}",
                          v['data_venda'],
                          v['cliente_nome'][:20] if v['cliente_nome'] else ''] for v in vendas]
            print(tabulate(table_data,
                          headers=['ID', 'Produto', 'Qtd', 'Preço Unit.', 'Total', 'Data', 'Cliente'],
                          tablefmt='grid'))
        else:
            print("📭 Nenhuma venda registrada.")
        
        self.pause()
    
    # ==================== SISTEMA ====================
    
    def sair(self):
        """Encerra o sistema"""
        self.show_header("Encerrando Sistema")
        print("👋 Obrigado por usar o Sistema de Gestão de Estoque!")
        print("🔒 Fechando conexão com banco de dados...")
        
        if self.db:
            self.db.disconnect()
        
        self.running = False
        print("✅ Sistema encerrado com sucesso!")
    
    def run(self):
        """Inicia o sistema"""
        self.show_header("Bem-vindo ao Sistema de Gestão de Estoque")
        
        if not self.connect_database():
            print("\n⚠️  Não foi possível conectar ao banco de dados.")
            print("📝 Verifique:")
            print("   1. MySQL está instalado e rodando")
            print("   2. Banco de dados 'gestao_estoque' foi criado")
            print("   3. Credenciais estão corretas")
            return
        
        self.pause()
        self.main_menu()

# ==================== MAIN ====================

if __name__ == "__main__":
    system = EstoqueSystem()
    system.run()