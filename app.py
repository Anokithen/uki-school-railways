from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import mysql.connector
import os

app = Flask(__name__)
CORS(app)

def get_db():
    return mysql.connector.connect(
        host=os.environ.get("MYSQLHOST", "localhost"),
        user=os.environ.get("MYSQLUSER", "root"),
        password=os.environ.get("MYSQLPASSWORD", "root123"),
        port=int(os.environ.get("MYSQLPORT", 3306))
    )

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS uki_school")
    cursor.execute("USE uki_school")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS check1 (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            age INT NOT NULL,
            gmail VARCHAR(255) NOT NULL UNIQUE
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

init_db()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json()
    name = data.get("name")
    age = data.get("age")
    gmail = data.get("gmail")

    if not name or not age or not gmail:
        return jsonify({"error": "All fields are required"}), 400

    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("USE uki_school")
        cursor.execute(
            "INSERT INTO check1 (name, age, gmail) VALUES (%s, %s, %s)",
            (name, age, gmail)
        )
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Student registered successfully"}), 201
    except mysql.connector.errors.IntegrityError:
        return jsonify({"error": "This Gmail address is already registered"}), 409
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
