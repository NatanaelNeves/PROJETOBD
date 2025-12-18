-- ============================================
-- SISTEMA DE GESTÃO DE ESTOQUE
-- Arquivo: 02_insert_data.sql
-- Descrição: Inserção de dados iniciais (20+ registros)
-- ============================================

USE gestao_estoque;

-- ============================================
-- INSERÇÃO: CATEGORIAS (5 registros)
-- ============================================
INSERT INTO categorias (nome, descricao) VALUES
('Eletrônicos', 'Produtos eletrônicos e acessórios tecnológicos'),
('Informática', 'Computadores, periféricos e componentes'),
('Escritório', 'Material de escritório e papelaria'),
('Móveis', 'Móveis e equipamentos para escritório'),
('Limpeza', 'Produtos de limpeza e higiene');

-- ============================================
-- INSERÇÃO: FORNECEDORES (5 registros)
-- ============================================
INSERT INTO fornecedores (nome, cnpj, telefone, email, endereco, cidade, estado, cep, ativo) VALUES
('Tech Solutions Ltda', '12.345.678/0001-90', '(11) 3456-7890', 'vendas@techsolutions.com.br', 
 'Av. Paulista, 1000', 'São Paulo', 'SP', '01310-100', TRUE),
 
('Info Distribuidora', '23.456.789/0001-01', '(21) 2345-6789', 'contato@infodist.com.br', 
 'Rua das Laranjeiras, 500', 'Rio de Janeiro', 'RJ', '22240-000', TRUE),
 
('Office Supplier Inc', '34.567.890/0001-12', '(31) 3234-5678', 'vendas@officesupplier.com.br', 
 'Av. Afonso Pena, 1500', 'Belo Horizonte', 'MG', '30130-000', TRUE),
 
('Móveis Modernos SA', '45.678.901/0001-23', '(41) 3345-6789', 'comercial@moveismodernos.com.br', 
 'Rua XV de Novembro, 200', 'Curitiba', 'PR', '80020-000', TRUE),
 
('Clean House Produtos', '56.789.012/0001-34', '(51) 3456-7890', 'vendas@cleanhouse.com.br', 
 'Av. Independência, 800', 'Porto Alegre', 'RS', '90035-000', TRUE);

-- ============================================
-- INSERÇÃO: PRODUTOS (25 registros)
-- ============================================

-- Produtos de Eletrônicos (5 produtos)
INSERT INTO produtos (nome, descricao, codigo_barras, preco_custo, preco_venda, quantidade, estoque_minimo, unidade_medida, categoria_id, fornecedor_id) VALUES
('Mouse Wireless Logitech M170', 'Mouse sem fio com alcance de 10 metros', '7891234567890', 35.00, 59.90, 50, 10, 'UN', 1, 1),
('Teclado Mecânico RGB', 'Teclado mecânico com iluminação RGB personalizável', '7891234567891', 180.00, 299.90, 30, 8, 'UN', 1, 1),
('Webcam Full HD 1080p', 'Webcam para streaming e videoconferências', '7891234567892', 150.00, 249.90, 25, 5, 'UN', 1, 1),
('Headset Gamer 7.1', 'Fone de ouvido gamer com som surround', '7891234567893', 120.00, 199.90, 40, 10, 'UN', 1, 1),
('Pen Drive 32GB USB 3.0', 'Pen drive de alta velocidade', '7891234567894', 25.00, 45.90, 100, 20, 'UN', 1, 1);

-- Produtos de Informática (5 produtos)
INSERT INTO produtos (nome, descricao, codigo_barras, preco_custo, preco_venda, quantidade, estoque_minimo, unidade_medida, categoria_id, fornecedor_id) VALUES
('SSD 480GB SATA', 'SSD para upgrade de computadores', '7891234567895', 220.00, 369.90, 45, 15, 'UN', 2, 2),
('Memória RAM DDR4 8GB', 'Memória RAM 8GB 2666MHz', '7891234567896', 140.00, 229.90, 60, 20, 'UN', 2, 2),
('HD Externo 1TB USB 3.0', 'HD portátil para backup', '7891234567897', 250.00, 399.90, 35, 10, 'UN', 2, 2),
('Cabo HDMI 2.0 2m', 'Cabo HDMI de alta velocidade', '7891234567898', 15.00, 29.90, 80, 25, 'UN', 2, 2),
('Hub USB 4 portas', 'Hub USB 3.0 com 4 portas', '7891234567899', 35.00, 59.90, 55, 15, 'UN', 2, 2);

-- Produtos de Escritório (5 produtos)
INSERT INTO produtos (nome, descricao, codigo_barras, preco_custo, preco_venda, quantidade, estoque_minimo, unidade_medida, categoria_id, fornecedor_id) VALUES
('Resma Papel A4 500 folhas', 'Papel sulfite branco 75g/m²', '7891234567800', 18.00, 29.90, 200, 50, 'UN', 3, 3),
('Caneta Esferográfica Azul', 'Caneta esferográfica ponta média', '7891234567801', 0.80, 1.50, 500, 100, 'UN', 3, 3),
('Grampeador de Mesa', 'Grampeador metálico capacidade 25 folhas', '7891234567802', 12.00, 24.90, 45, 10, 'UN', 3, 3),
('Pasta Suspensa', 'Pasta suspensa kraft', '7891234567803', 2.50, 4.90, 300, 80, 'UN', 3, 3),
('Calculadora de Mesa 12 dígitos', 'Calculadora com display grande', '7891234567804', 25.00, 44.90, 35, 10, 'UN', 3, 3);

-- Produtos de Móveis (5 produtos)
INSERT INTO produtos (nome, descricao, codigo_barras, preco_custo, preco_venda, quantidade, estoque_minimo, unidade_medida, categoria_id, fornecedor_id) VALUES
('Cadeira Escritório Ergonômica', 'Cadeira com ajuste de altura e apoio lombar', '7891234567805', 350.00, 599.90, 20, 5, 'UN', 4, 4),
('Mesa para Computador', 'Mesa com suporte para teclado', '7891234567806', 280.00, 479.90, 15, 3, 'UN', 4, 4),
('Estante de Aço 5 Prateleiras', 'Estante metálica capacidade 150kg por prateleira', '7891234567807', 200.00, 349.90, 25, 5, 'UN', 4, 4),
('Armário Alto 2 Portas', 'Armário de madeira MDF', '7891234567808', 420.00, 699.90, 12, 3, 'UN', 4, 4),
('Gaveteiro Volante', 'Gaveteiro móvel com 3 gavetas', '7891234567809', 180.00, 299.90, 18, 4, 'UN', 4, 4);

-- Produtos de Limpeza (5 produtos)
INSERT INTO produtos (nome, descricao, codigo_barras, preco_custo, preco_venda, quantidade, estoque_minimo, unidade_medida, categoria_id, fornecedor_id) VALUES
('Desinfetante 5L', 'Desinfetante multiuso concentrado', '7891234567810', 12.00, 22.90, 80, 20, 'UN', 5, 5),
('Sabão Líquido 500ml', 'Sabão líquido para limpeza geral', '7891234567811', 5.00, 9.90, 120, 30, 'UN', 5, 5),
('Álcool Gel 70% 500ml', 'Álcool em gel para higienização', '7891234567812', 8.00, 15.90, 150, 40, 'UN', 5, 5),
('Papel Toalha 2 rolos', 'Papel toalha absorvente', '7891234567813', 6.00, 11.90, 180, 50, 'UN', 5, 5),
('Saco de Lixo 100L pacote com 10', 'Saco de lixo reforçado', '7891234567814', 8.50, 15.90, 90, 25, 'UN', 5, 5);

-- ============================================
-- INSERÇÃO: COMPRAS (15 registros)
-- ============================================
INSERT INTO compras (produto_id, quantidade, preco_unitario, valor_total, data_compra, numero_nota, fornecedor_nome, observacoes) VALUES
-- Compras de Janeiro 2024
(1, 50, 35.00, 1750.00, '2024-01-10', 'NF-001234', 'Tech Solutions Ltda', 'Primeira compra do ano'),
(2, 30, 180.00, 5400.00, '2024-01-10', 'NF-001234', 'Tech Solutions Ltda', 'Primeira compra do ano'),
(6, 50, 220.00, 11000.00, '2024-01-15', 'NF-002345', 'Info Distribuidora', 'Reposição de estoque'),
(7, 60, 140.00, 8400.00, '2024-01-15', 'NF-002345', 'Info Distribuidora', 'Reposição de estoque'),
(11, 200, 18.00, 3600.00, '2024-01-20', 'NF-003456', 'Office Supplier Inc', 'Estoque mensal'),

-- Compras de Fevereiro 2024
(12, 500, 0.80, 400.00, '2024-02-05', 'NF-004567', 'Office Supplier Inc', 'Grande volume'),
(16, 20, 350.00, 7000.00, '2024-02-10', 'NF-005678', 'Móveis Modernos SA', 'Entrega programada'),
(17, 15, 280.00, 4200.00, '2024-02-10', 'NF-005678', 'Móveis Modernos SA', 'Entrega programada'),
(21, 80, 12.00, 960.00, '2024-02-15', 'NF-006789', 'Clean House Produtos', 'Pedido mensal'),
(23, 150, 8.00, 1200.00, '2024-02-15', 'NF-006789', 'Clean House Produtos', 'Pedido mensal'),

-- Compras de Março 2024
(3, 25, 150.00, 3750.00, '2024-03-01', 'NF-007890', 'Tech Solutions Ltda', 'Nova linha de produtos'),
(8, 35, 250.00, 8750.00, '2024-03-05', 'NF-008901', 'Info Distribuidora', 'Reposição'),
(13, 45, 12.00, 540.00, '2024-03-10', 'NF-009012', 'Office Supplier Inc', 'Pedido regular'),
(18, 25, 200.00, 5000.00, '2024-03-15', 'NF-010123', 'Móveis Modernos SA', 'Novo estoque'),
(24, 180, 6.00, 1080.00, '2024-03-20', 'NF-011234', 'Clean House Produtos', 'Compra trimestral');

-- ============================================
-- INSERÇÃO: VENDAS (20 registros)
-- ============================================
INSERT INTO vendas (produto_id, quantidade, preco_unitario, valor_total, data_venda, cliente_nome, forma_pagamento, observacoes) VALUES
-- Vendas de Janeiro 2024
(1, 5, 59.90, 299.50, '2024-01-12', 'João Silva', 'Cartão Débito', 'Cliente regular'),
(2, 2, 299.90, 599.80, '2024-01-13', 'Maria Santos', 'PIX', 'Primeira compra'),
(11, 10, 29.90, 299.00, '2024-01-15', 'Empresa ABC Ltda', 'Boleto', 'Venda corporativa'),
(12, 50, 1.50, 75.00, '2024-01-18', 'Escola Municipal', 'Boleto', 'Licitação'),
(21, 8, 22.90, 183.20, '2024-01-22', 'Condomínio Vista Bela', 'Transferência', 'Pedido mensal'),

-- Vendas de Fevereiro 2024
(3, 3, 249.90, 749.70, '2024-02-02', 'Pedro Oliveira', 'Cartão Crédito', 'Parcelado 3x'),
(6, 5, 369.90, 1849.50, '2024-02-05', 'TechFix Informática', 'PIX', 'Revenda'),
(7, 10, 229.90, 2299.00, '2024-02-08', 'TechFix Informática', 'PIX', 'Revenda'),
(16, 3, 599.90, 1799.70, '2024-02-12', 'Escritório Advocacia Lima', 'Boleto', 'Projeto novo escritório'),
(17, 2, 479.90, 959.80, '2024-02-12', 'Escritório Advocacia Lima', 'Boleto', 'Projeto novo escritório'),

-- Vendas de Março 2024
(4, 6, 199.90, 1199.40, '2024-03-03', 'Cyber Arena Games', 'PIX', 'Equipamento lan house'),
(5, 15, 45.90, 688.50, '2024-03-05', 'Ana Costa', 'Cartão Débito', 'Brindes empresa'),
(8, 4, 399.90, 1599.60, '2024-03-08', 'Carlos Mendes', 'Cartão Crédito', 'Backup pessoal'),
(13, 10, 24.90, 249.00, '2024-03-10', 'Papelaria Central', 'Dinheiro', 'Revenda'),
(14, 30, 4.90, 147.00, '2024-03-12', 'Escritório Contabilidade', 'PIX', 'Material mensal'),
(22, 20, 9.90, 198.00, '2024-03-15', 'Hospital São Lucas', 'Boleto', 'Material limpeza'),
(23, 30, 15.90, 477.00, '2024-03-18', 'Shopping Center Norte', 'Transferência', 'Pedido semanal'),
(24, 25, 11.90, 297.50, '2024-03-20', 'Condomínio Vista Bela', 'PIX', 'Limpeza mensal'),
(25, 15, 15.90, 238.50, '2024-03-22', 'Restaurante Sabor & Cia', 'Dinheiro', 'Reposição'),
(9, 8, 29.90, 239.20, '2024-03-25', 'InfoTech Solutions', 'PIX', 'Material técnico');

-- ============================================
-- VERIFICAÇÃO DOS DADOS INSERIDOS
-- ============================================
SELECT 'DADOS INSERIDOS COM SUCESSO!' AS Status;
SELECT '' AS '';
SELECT 'Resumo da Inserção:' AS Informacao;
SELECT COUNT(*) AS Total, 'Categorias' AS Tabela FROM categorias
UNION ALL
SELECT COUNT(*), 'Fornecedores' FROM fornecedores
UNION ALL
SELECT COUNT(*), 'Produtos' FROM produtos
UNION ALL
SELECT COUNT(*), 'Compras' FROM compras
UNION ALL
SELECT COUNT(*), 'Vendas' FROM vendas;

SELECT '' AS '';
SELECT 'Estoque Atual por Categoria:' AS Informacao;
SELECT 
    c.nome AS Categoria,
    COUNT(p.id) AS Total_Produtos,
    SUM(p.quantidade) AS Quantidade_Estoque,
    CONCAT('R$ ', FORMAT(SUM(p.quantidade * p.preco_custo), 2)) AS Valor_Custo,
    CONCAT('R$ ', FORMAT(SUM(p.quantidade * p.preco_venda), 2)) AS Valor_Venda
FROM categorias c
LEFT JOIN produtos p ON c.id = p.categoria_id
GROUP BY c.id, c.nome
ORDER BY c.nome;

SELECT '' AS '';
SELECT 'Produtos com Estoque Baixo:' AS Alerta;
SELECT 
    nome AS Produto,
    quantidade AS Estoque_Atual,
    estoque_minimo AS Estoque_Minimo,
    (estoque_minimo - quantidade) AS Precisa_Comprar
FROM produtos
WHERE quantidade <= estoque_minimo
ORDER BY (estoque_minimo - quantidade) DESC;