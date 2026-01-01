from database import get_connection, create_tables

def seed():
    create_tables()
    conn = get_connection()
    cursor = conn.cursor()

    static_rates = [
        ("INR", "USD", 0.012),
        ("USD", "INR", 83),
        ("INR", "EUR", 0.011),
        ("EUR", "INR", 90),
        ("USD", "EUR", 0.92),
        ("EUR", "USD", 1.08)
    ]

    cursor.executemany("""
        INSERT INTO rates (from_currency, to_currency, rate)
        VALUES (?, ?, ?)
    """, static_rates)

    conn.commit()
    conn.close()
    print("Static currency rates inserted!")

if __name__ == "__main__":
    seed()