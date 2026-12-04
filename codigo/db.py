import sqlite3
from pathlib import Path

ARQUIVO = Path(__file__).with_name("eucomida.db")

PRATOS = [
    ("Lanches", "🍔", "X-Burger da Casa", "Pão brioche, carne 160g, queijo e molho especial", 28.90),
    ("Lanches", "🌭", "Hot Dog Duplo", "Duas salsichas, purê, batata palha e milho", 19.90),
    ("Lanches", "🥪", "Sanduíche de Frango", "Frango desfiado, alface, tomate e maionese", 22.50),
    ("Pratos", "🍝", "Macarrão à Bolonhesa", "Molho caseiro de carne e parmesão", 34.90),
    ("Pratos", "🍛", "Prato Feito Completo", "Arroz, feijão, bife, batata frita e salada", 32.00),
    ("Pratos", "🍤", "Camarão ao Alho", "Camarões salteados no alho com arroz", 49.90),
    ("Pizzas", "🍕", "Pizza Margherita", "Média, 6 fatias, molho, muçarela e manjericão", 44.00),
    ("Pizzas", "🍕", "Pizza Calabresa", "Média, 6 fatias, calabresa e cebola", 46.00),
    ("Bebidas", "🥤", "Refrigerante Lata", "350ml, gelado", 6.00),
    ("Bebidas", "🧃", "Suco Natural", "Laranja ou limão, 500ml", 9.00),
    ("Sobremesas", "🍮", "Pudim de Leite", "Fatia generosa com calda de caramelo", 12.00),
    ("Sobremesas", "🍫", "Brownie com Sorvete", "Brownie quente com bola de baunilha", 18.00),
]

SCHEMA = """
CREATE TABLE IF NOT EXISTS usuarios (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    nome       TEXT NOT NULL,
    email      TEXT NOT NULL UNIQUE,
    telefone   TEXT NOT NULL,
    endereco   TEXT NOT NULL,
    senha_hash TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS pratos (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    categoria TEXT NOT NULL,
    imagem    TEXT NOT NULL,
    nome      TEXT NOT NULL,
    descricao TEXT NOT NULL,
    preco     REAL NOT NULL CHECK (preco > 0)
);
CREATE TABLE IF NOT EXISTS pedidos (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,   -- número único, sem repetição
    usuario_id  INTEGER NOT NULL REFERENCES usuarios(id),
    endereco    TEXT NOT NULL,
    telefone    TEXT NOT NULL,
    pagamento   TEXT NOT NULL,
    subtotal    REAL NOT NULL,
    taxa        REAL NOT NULL,
    total       REAL NOT NULL,
    criado_em   REAL NOT NULL,
    prep_min    INTEGER NOT NULL,
    entrega_min INTEGER NOT NULL,
    entregador  TEXT NOT NULL,
    cancelado   INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS itens_pedido (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    pedido_id      INTEGER NOT NULL REFERENCES pedidos(id) ON DELETE CASCADE,
    prato_id       INTEGER NOT NULL REFERENCES pratos(id),
    nome_prato     TEXT NOT NULL,
    preco_unitario REAL NOT NULL,
    quantidade     INTEGER NOT NULL CHECK (quantidade > 0)
);
"""


def conectar():
    con = sqlite3.connect(ARQUIVO)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript(SCHEMA)
    if con.execute("SELECT COUNT(*) FROM pratos").fetchone()[0] == 0:
        with con:
            con.executemany(
                "INSERT INTO pratos (categoria, imagem, nome, descricao, preco) VALUES (?,?,?,?,?)",
                PRATOS)
    return con
