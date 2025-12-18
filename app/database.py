"""
Sistema de Gestão de Estoque
Módulo: Conexão com Banco de Dados
Descrição: Gerencia a conexão com MySQL usando prepared statements
"""

import mysql.connector
from mysql.connector import Error
from typing import Optional, List, Tuple, Any
import os

class Database:
    """Classe para gerenciar conexão e operações no banco de dados"""
    
    def __init__(self, host: str = 'localhost', 
                 database: str = 'gestao_estoque',
                 user: str = 'root', 
                 password: str = 'root'):  # ← Senha padrão para desenvolvimento
        """
        Inicializa configurações de conexão
        
        Args:
            host: Endereço do servidor MySQL
            database: Nome do banco de dados
            user: Usuário do MySQL
            password: Senha do MySQL
        
        Exemplo:
            password: str = 'minhasenha123'
        """
        self.host = host
        self.database = database
        self.user = user
        self.password = password
        self.connection = None
        self.cursor = None
    
    def connect(self) -> bool:
        """
        Estabelece conexão com o banco de dados
        
        Returns:
            bool: True se conectou com sucesso, False caso contrário
        """
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password,
                charset='utf8mb4',
                collation='utf8mb4_unicode_ci'
            )
            
            if self.connection.is_connected():
                self.cursor = self.connection.cursor(dictionary=True)
                return True
                
        except Error as e:
            print(f"❌ Erro ao conectar ao MySQL: {e}")
            return False
    
    def disconnect(self):
        """Fecha a conexão com o banco de dados"""
        if self.connection and self.connection.is_connected():
            if self.cursor:
                self.cursor.close()
            self.connection.close()
    
    def execute_query(self, query: str, params: Optional[Tuple] = None) -> bool:
        """
        Executa query de modificação (INSERT, UPDATE, DELETE)
        Usa prepared statements para prevenir SQL Injection
        
        Args:
            query: Query SQL com placeholders %s
            params: Tupla com parâmetros para a query
            
        Returns:
            bool: True se executou com sucesso, False caso contrário
        """
        try:
            self.cursor.execute(query, params or ())
            self.connection.commit()
            return True
        except Error as e:
            print(f"❌ Erro ao executar query: {e}")
            self.connection.rollback()
            return False
    
    def fetch_all(self, query: str, params: Optional[Tuple] = None) -> List[dict]:
        """
        Executa query de consulta e retorna todos os resultados
        Usa prepared statements para prevenir SQL Injection
        
        Args:
            query: Query SQL com placeholders %s
            params: Tupla com parâmetros para a query
            
        Returns:
            List[dict]: Lista de dicionários com os resultados
        """
        try:
            self.cursor.execute(query, params or ())
            return self.cursor.fetchall()
        except Error as e:
            print(f"❌ Erro ao buscar dados: {e}")
            return []
    
    def fetch_one(self, query: str, params: Optional[Tuple] = None) -> Optional[dict]:
        """
        Executa query de consulta e retorna apenas um resultado
        Usa prepared statements para prevenir SQL Injection
        
        Args:
            query: Query SQL com placeholders %s
            params: Tupla com parâmetros para a query
            
        Returns:
            dict: Dicionário com o resultado ou None
        """
        try:
            self.cursor.execute(query, params or ())
            return self.cursor.fetchone()
        except Error as e:
            print(f"❌ Erro ao buscar dado: {e}")
            return None
    
    def get_last_insert_id(self) -> int:
        """
        Retorna o ID do último registro inserido
        
        Returns:
            int: ID do último insert
        """
        return self.cursor.lastrowid
    
    def test_connection(self) -> bool:
        """
        Testa a conexão com o banco de dados
        
        Returns:
            bool: True se a conexão está ativa
        """
        try:
            if self.connection and self.connection.is_connected():
                self.cursor.execute("SELECT 1")
                return True
            return False
        except Error:
            return False

# Função helper para criar conexão
def get_database_connection() -> Optional[Database]:
    """
    Cria e retorna uma conexão com o banco de dados
    
    Returns:
        Database: Objeto de conexão ou None se falhar
    """
    db = Database()
    if db.connect():
        return db
    return None