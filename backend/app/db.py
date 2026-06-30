import sqlite3
from pathlib import Path

# INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
DB_PATH = Path(__file__).resolve().parents[2] / "vulnshop.db"

def get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_conn()
    conn.executescript('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        email TEXT,
        password TEXT,
        role TEXT DEFAULT 'user',
        bio TEXT DEFAULT '',
        api_key TEXT DEFAULT 'sk_test_example_123456'
    );
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        description TEXT,
        price REAL,
        owner_id INTEGER
    );
    CREATE TABLE IF NOT EXISTS carts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        product_id INTEGER,
        quantity INTEGER
    );
    CREATE TABLE IF NOT EXISTS comments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        post_id INTEGER,
        body TEXT
    );
    CREATE TABLE IF NOT EXISTS contacts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT,
        message TEXT
    );
    ''')
    conn.execute("INSERT OR IGNORE INTO users(username,email,password,role) VALUES('admin','admin@example.local','admin123','admin')")
    conn.execute("INSERT OR IGNORE INTO users(username,email,password,role) VALUES('alice','alice@example.local','password','user')")
    conn.execute("INSERT OR IGNORE INTO products(id,name,description,price,owner_id) VALUES(1,'Demo Laptop','Training product',499.99,1)")
    conn.execute("INSERT OR IGNORE INTO products(id,name,description,price,owner_id) VALUES(2,'USB Rubber Duck','Testing gadget',39.99,1)")
    conn.commit()
    conn.close()
