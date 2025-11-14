import sqlite3
import pandas as pd
import os

DB_NAME = "ecommerce.db"
DATA_DIR = "data"

def create_schema(conn):
    conn.executescript("""
    PRAGMA foreign_keys = ON;

    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY,
        first_name TEXT,
        last_name TEXT,
        email TEXT,
        created_at TEXT,
        city TEXT,
        country TEXT
    );

    CREATE TABLE IF NOT EXISTS categories (
        category_id INTEGER PRIMARY KEY,
        name TEXT
    );

    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY,
        name TEXT,
        category_id INTEGER,
        price REAL,
        sku TEXT,
        FOREIGN KEY(category_id) REFERENCES categories(category_id)
    );

    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        order_date TEXT,
        status TEXT,
        total_amount REAL,
        FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
    );

    CREATE TABLE IF NOT EXISTS order_items (
        order_item_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        product_id INTEGER,
        quantity INTEGER,
        unit_price REAL,
        FOREIGN KEY(order_id) REFERENCES orders(order_id),
        FOREIGN KEY(product_id) REFERENCES products(product_id)
    );
    """)

def load_csv(conn, table_name):
    df = pd.read_csv(os.path.join(DATA_DIR, f"{table_name}.csv"))
    df.to_sql(table_name, conn, if_exists="append", index=False)

def update_totals(conn):
    cur = conn.cursor()
    cur.execute("""
    SELECT order_id, SUM(quantity * unit_price)
    FROM order_items
    GROUP BY order_id
    """)
    for order_id, total in cur.fetchall():
        cur.execute(
            "UPDATE orders SET total_amount=? WHERE order_id=?",
            (total, order_id)
        )
    conn.commit()

def main():
    conn = sqlite3.connect(DB_NAME)
    create_schema(conn)

    for table in ["customers", "categories", "products", "orders", "order_items"]:
        load_csv(conn, table)

    update_totals(conn)

    print("\nDatabase successfully created → ecommerce.db")
    conn.close()

if __name__ == "__main__":
    main()
