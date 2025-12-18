-- ============================================
-- SISTEMA DE GESTÃO DE ESTOQUE
-- Arquivo: 01_create_database.sql
-- Descrição: Criação do banco de dados e tabelas
-- ============================================

-- Criar banco de dados
DROP DATABASE IF EXISTS gestao_estoque;
CREATE DATABASE gestao_estoque CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE gestao_estoque;

-- ============================================
-- TABELA: CATEGORIAS
-- Descrição: Armazena as categorias dos produtos
-- ============================================
CREATE TABLE categorias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    descricao TEXT,
    CONSTRAINT uk_categoria_nome UNIQUE (nome)
) ENGINE=InnoDB;

-- ============================================
-- TABELA: FORNECEDORES
-- Descrição: Armazena informações dos fornecedores
-- ============================================
CREATE TABLE fornecedores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(200) NOT NULL,
    cnpj VARCHAR(18) NOT NULL,
    telefone VARCHAR(20),
    email VARCHAR(100),
    endereco TEXT,
    cidade VARCHAR(100),
    estado CHAR(2),
    cep VARCHAR(10),
    data_cadastro DATE NOT NULL DEFAULT (CURRENT_DATE),
    ativo BOOLEAN DEFAULT TRUE,
    CONSTRAINT uk_fornecedor_cnpj UNIQUE (cnpj),
    CONSTRAINT chk_cnpj_formato CHECK (cnpj REGEXP '^[0-9]{2}\.[0-9]{3}\.[0-9]{3}/[0-9]{4}-[0-9]{2}$')
) ENGINE=InnoDB;

-- ============================================
-- TABELA: PRODUTOS
-- Descrição: Armazena informações dos produtos
-- ============================================
CREATE TABLE produtos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(200) NOT NULL,
    descricao TEXT,
    codigo_barras VARCHAR(50),
    preco_custo DECIMAL(10, 2) NOT NULL,
    preco_venda DECIMAL(10, 2) NOT NULL,
    quantidade INT NOT NULL DEFAULT 0,
    estoque_minimo INT NOT NULL DEFAULT 10,
    estoque_maximo INT DEFAULT 1000,
    unidade_medida VARCHAR(20) DEFAULT 'UN',
    categoria_id INT NOT NULL,
    fornecedor_id INT NOT NULL,
    data_cadastro DATE NOT NULL DEFAULT (CURRENT_DATE),
    ativo BOOLEAN DEFAULT TRUE,
    
    -- Constraints
    CONSTRAINT fk_produto_categoria FOREIGN KEY (categoria_id) 
        REFERENCES categorias(id) ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT fk_produto_fornecedor FOREIGN KEY (fornecedor_id) 
        REFERENCES fornecedores(id) ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT chk_preco_custo CHECK (preco_custo >= 0),
    CONSTRAINT chk_preco_venda CHECK (preco_venda >= 0),
    CONSTRAINT chk_quantidade CHECK (quantidade >= 0),
    CONSTRAINT chk_estoque_minimo CHECK (estoque_minimo >= 0),
    CONSTRAINT uk_codigo_barras UNIQUE (codigo_barras)
) ENGINE=InnoDB;

-- ============================================
-- TABELA: COMPRAS
-- Descrição: Registra as compras de produtos
-- ============================================
CREATE TABLE compras (
    id INT AUTO_INCREMENT PRIMARY KEY,
    produto_id INT NOT NULL,
    quantidade INT NOT NULL,
    preco_unitario DECIMAL(10, 2) NOT NULL,
    valor_total DECIMAL(12, 2) NOT NULL,
    data_compra DATE NOT NULL DEFAULT (CURRENT_DATE),
    numero_nota VARCHAR(50),
    fornecedor_nome VARCHAR(200),
    observacoes TEXT,
    
    -- Constraints
    CONSTRAINT fk_compra_produto FOREIGN KEY (produto_id) 
        REFERENCES produtos(id) ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT chk_compra_quantidade CHECK (quantidade > 0),
    CONSTRAINT chk_compra_preco CHECK (preco_unitario >= 0),
    CONSTRAINT chk_compra_total CHECK (valor_total >= 0)
) ENGINE=InnoDB;

-- ============================================
-- TABELA: VENDAS
-- Descrição: Registra as vendas de produtos
-- ============================================
CREATE TABLE vendas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    produto_id INT NOT NULL,
    quantidade INT NOT NULL,
    preco_unitario DECIMAL(10, 2) NOT NULL,
    valor_total DECIMAL(12, 2) NOT NULL,
    data_venda DATE NOT NULL DEFAULT (CURRENT_DATE),
    cliente_nome VARCHAR(200),
    forma_pagamento VARCHAR(50),
    observacoes TEXT,
    
    -- Constraints
    CONSTRAINT fk_venda_produto FOREIGN KEY (produto_id) 
        REFERENCES produtos(id) ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT chk_venda_quantidade CHECK (quantidade > 0),
    CONSTRAINT chk_venda_preco CHECK (preco_unitario >= 0),
    CONSTRAINT chk_venda_total CHECK (valor_total >= 0)
) ENGINE=InnoDB;

-- ============================================
-- ÍNDICES PARA OTIMIZAÇÃO
-- ============================================
CREATE INDEX idx_produto_nome ON produtos(nome);
CREATE INDEX idx_produto_categoria ON produtos(categoria_id);
CREATE INDEX idx_produto_fornecedor ON produtos(fornecedor_id);
CREATE INDEX idx_compra_data ON compras(data_compra);
CREATE INDEX idx_venda_data ON vendas(data_venda);
CREATE INDEX idx_fornecedor_nome ON fornecedores(nome);

-- ============================================
-- TRIGGERS
-- ============================================

-- Trigger para atualizar estoque após compra
DELIMITER $$
CREATE TRIGGER trg_after_compra_insert
AFTER INSERT ON compras
FOR EACH ROW
BEGIN
    UPDATE produtos 
    SET quantidade = quantidade + NEW.quantidade
    WHERE id = NEW.produto_id;
END$$
DELIMITER ;

-- Trigger para atualizar estoque após venda
DELIMITER $$
CREATE TRIGGER trg_after_venda_insert
AFTER INSERT ON vendas
FOR EACH ROW
BEGIN
    UPDATE produtos 
    SET quantidade = quantidade - NEW.quantidade
    WHERE id = NEW.produto_id;
END$$
DELIMITER ;

-- Trigger para validar estoque antes de venda
DELIMITER $$
CREATE TRIGGER trg_before_venda_insert
BEFORE INSERT ON vendas
FOR EACH ROW
BEGIN
    DECLARE qtd_estoque INT;
    SELECT quantidade INTO qtd_estoque FROM produtos WHERE id = NEW.produto_id;
    
    IF qtd_estoque < NEW.quantidade THEN
        SIGNAL SQLSTATE '45000' 
        SET MESSAGE_TEXT = 'Estoque insuficiente para realizar a venda';
    END IF;
END$$
DELIMITER ;

-- ============================================
-- VIEWS ÚTEIS
-- ============================================

-- View: Produtos com informações completas
CREATE VIEW vw_produtos_completo AS
SELECT 
    p.id,
    p.nome,
    p.descricao,
    p.codigo_barras,
    p.preco_custo,
    p.preco_venda,
    p.quantidade,
    p.estoque_minimo,
    p.unidade_medida,
    c.nome AS categoria,
    f.nome AS fornecedor,
    f.telefone AS fornecedor_telefone,
    p.data_cadastro,
    CASE 
        WHEN p.quantidade <= p.estoque_minimo THEN 'CRÍTICO'
        WHEN p.quantidade <= (p.estoque_minimo * 1.5) THEN 'BAIXO'
        ELSE 'NORMAL'
    END AS status_estoque,
    (p.preco_venda - p.preco_custo) AS margem_lucro,
    ROUND(((p.preco_venda - p.preco_custo) / p.preco_custo * 100), 2) AS margem_lucro_percentual
FROM produtos p
INNER JOIN categorias c ON p.categoria_id = c.id
INNER JOIN fornecedores f ON p.fornecedor_id = f.id;

-- View: Produtos com estoque baixo
CREATE VIEW vw_produtos_estoque_baixo AS
SELECT 
    p.id,
    p.nome,
    p.quantidade AS estoque_atual,
    p.estoque_minimo,
    (p.estoque_minimo - p.quantidade) AS quantidade_comprar,
    f.nome AS fornecedor,
    f.telefone AS fornecedor_telefone
FROM produtos p
INNER JOIN fornecedores f ON p.fornecedor_id = f.id
WHERE p.quantidade <= p.estoque_minimo AND p.ativo = TRUE;

-- View: Resumo de movimentações
CREATE VIEW vw_movimentacao_estoque AS
SELECT 
    p.id AS produto_id,
    p.nome AS produto,
    COALESCE(SUM(c.quantidade), 0) AS total_compras,
    COALESCE(SUM(v.quantidade), 0) AS total_vendas,
    p.quantidade AS estoque_atual
FROM produtos p
LEFT JOIN compras c ON p.id = c.produto_id
LEFT JOIN vendas v ON p.id = v.produto_id
GROUP BY p.id, p.nome, p.quantidade;

-- ============================================
-- MENSAGEM DE SUCESSO
-- ============================================
SELECT 'Banco de dados criado com sucesso!' AS Mensagem;
SELECT 'Total de tabelas criadas: 5' AS Info;
SELECT 'Total de views criadas: 3' AS Info;
SELECT 'Total de triggers criados: 3' AS Info;