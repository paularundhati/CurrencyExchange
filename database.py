import sqlite3

DB_NAME = "currency.db"

def get_connection():
    """
    Open a connection to the SQLite database.
    Each call returns a new connection.
    """
    conn = sqlite3.connect(DB_NAME)
    # This makes rows behave like dictionaries: row["column_name"]
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS rates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            from_currency TEXT NOT NULL,
            to_currency TEXT NOT NULL,
            rate REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()
    print("Tables created successfully.")

if __name__ == "__main__":
    create_tables()