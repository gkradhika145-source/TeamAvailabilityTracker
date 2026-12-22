
from flask import Flask, render_template, jsonify, request
import sqlite3

app = Flask(__name__)

DATABASE = "team.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            available INTEGER NOT NULL DEFAULT 0
        )
    """)

    count = conn.execute(
        "SELECT COUNT(*) FROM members"
    ).fetchone()[0]

    if count == 0:
        members = [
            ("Aarav", "Team Leader", 1),
            ("Priya", "Frontend Developer", 1),
            ("Rahul", "Backend Developer", 0),
            ("Sneha", "UI/UX Designer", 1),
            ("Arjun", "Tester", 0),
            ("Meera", "Project Manager", 1)
        ]

        conn.executemany(
            "INSERT INTO members (name, role, available) VALUES (?, ?, ?)",
            members
        )

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/members", methods=["GET"])
def get_members():
    conn = get_db()
    members = conn.execute(
        "SELECT * FROM members ORDER BY id"
    ).fetchall()
    conn.close()

    return jsonify([dict(member) for member in members])


@app.route("/members/<int:member_id>", methods=["PATCH"])
def update_member(member_id):
    data = request.get_json(silent=True) or {}

    if "available" not in data or not isinstance(data["available"], bool):
        return jsonify({"error": "Invalid availability value"}), 400

    conn = get_db()

    cursor = conn.execute(
        "UPDATE members SET available = ? WHERE id = ?",
        (int(data["available"]), member_id)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Member not found"}), 404

    return jsonify({
        "success": True,
        "id": member_id,
        "available": data["available"]
    })


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
