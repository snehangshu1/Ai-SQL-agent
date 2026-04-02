def init_db():
    import sqlite3

    conn = sqlite3.connect("data.db", check_same_thread=False)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER,
        name TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER,
        customer_id INTEGER,
        amount REAL,
        date TEXT
    )
    """)

    # clear old data
    cursor.execute("DELETE FROM customers")
    cursor.execute("DELETE FROM orders")

    cursor.executemany("INSERT INTO customers VALUES (?, ?)", [
        (1, "Alice"),
        (2, "Bob")
    ])

    cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", [
        (1, 1, 200, "2024-01-01"),
        (2, 1, 200, "2024-01-02"),
        (3, 2, 200, "2024-01-03")
    ])

    conn.commit()

    return conn, cursor