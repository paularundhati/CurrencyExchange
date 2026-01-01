from flask import Flask, jsonify, request
from database import get_connection

app = Flask(__name__)

@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/")
def home():
    return jsonify({"message": "Welcome to Currency Exchange API"})



@app.route("/rates", methods=["GET"])
def get_rates():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT from_currency, to_currency, rate FROM rates")
    rows = cursor.fetchall()
    conn.close()

    rates = []
    for row in rows:
        rates.append({
            "from": row["from_currency"],
            "to": row["to_currency"],
            "rate": row["rate"]
        })

    return jsonify({"rates": rates})

@app.route("/convert", methods=["GET"])
def convert():
    # 1. Read query parameters
    from_currency = request.args.get("from")
    to_currency = request.args.get("to")
    amount_str = request.args.get("amount", "1")

    # 2. Validate required parameters
    if not from_currency or not to_currency:
        return jsonify({"error": "Missing 'from' or 'to' parameter"}), 400

    # 3. Validate amount
    try:
        amount = float(amount_str)
    except ValueError:
        return jsonify({"error": "Amount must be a number"}), 400

    # 4. Connect to database
    conn = get_connection()
    cursor = conn.cursor()

    # 5. Fetch rate from DB
    cursor.execute("""
        SELECT rate FROM rates
        WHERE from_currency = ? AND to_currency = ?
    """, (from_currency.upper(), to_currency.upper()))

    row = cursor.fetchone()
    conn.close()

    # 6. If no rate found
    if row is None:
        return jsonify({"error": "Rate not found"}), 404

    # 7. Calculate conversion
    rate = row["rate"]
    converted_amount = amount * rate

    # 8. Return JSON response
    return jsonify({
        "from": from_currency.upper(),
        "to": to_currency.upper(),
        "amount": amount,
        "rate": rate,
        "converted_amount": converted_amount
    })


from flask import send_from_directory

@app.route("/frontend")
def frontend():
    return send_from_directory("./", "index.html")

if __name__ == "__main__":
    app.run(debug=True)

