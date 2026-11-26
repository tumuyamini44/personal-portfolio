from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# Create database and table
def init_db():
    with sqlite3.connect("portfolio.db") as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

@app.route("/")
def home():
    return render_template("index.html")

# Save contact form details
@app.route("/contact", methods=["POST"])
def contact():
    data = request.get_json()

    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    message = data.get("message", "").strip()

    if not name or not email or not message:
        return jsonify({"message": "Please fill in all fields."}), 400

    with sqlite3.connect("portfolio.db") as conn:
        conn.execute(
            "INSERT INTO messages (name, email, message) VALUES (?, ?, ?)",
            (name, email, message)
        )

    return jsonify({"message": "Your message has been saved successfully!"})

if __name__ == "__main__":
    init_db()
    app.run(debug=True)