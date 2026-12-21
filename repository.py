import sqlite3
import csv
from datetime import datetime

class PriceRepository:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT UNIQUE, title TEXT, target_price REAL)""")
            conn.execute("""CREATE TABLE IF NOT EXISTS price_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER, price REAL, timestamp TEXT,
                FOREIGN KEY(product_id) REFERENCES products(id))""")

    def add_product(self, url: str, title: str, target_price=None):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("INSERT OR IGNORE INTO products (url, title, target_price) VALUES (?, ?, ?)",
                         (url, title, target_price))

    def save_price(self, url: str, price: float):
        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute("SELECT id FROM products WHERE url = ?", (url,)).fetchone()
            if row:
                conn.execute("INSERT INTO price_history (product_id, price, timestamp) VALUES (?, ?, ?)",
                             (row[0], price, datetime.now().isoformat()))

    def export_csv(self, url: str, path: str):
        with sqlite3.connect(self.db_path) as conn:
            rows = conn.execute("""SELECT p.title, h.price, h.timestamp FROM price_history h
                JOIN products p ON p.id = h.product_id WHERE p.url = ? ORDER BY h.timestamp""", (url,)).fetchall()
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["title", "price", "timestamp"])
            w.writerows(rows)
