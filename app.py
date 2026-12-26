"""CRM workflow tracker (sample) — department status tracking and follow-up."""
import sqlite3
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
DB = "crm.db"


def db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with db() as conn:
        conn.executescript(open("schema.sql").read())
        if conn.execute("SELECT COUNT(*) FROM work_items").fetchone()[0] == 0:
            conn.executemany(
                "INSERT INTO work_items (client_name, department, status, assigned_to, due_date) VALUES (?,?,?,?,?)",
                [("Demo Client A", "Design", "In Progress", "Team 1", "2026-01-10"),
                 ("Demo Client B", "Production", "Pending", "Team 2", "2026-01-05"),
                 ("Demo Client C", "Dispatch", "Completed", "Team 1", "2026-01-02")],
            )


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/items")
def list_items():
    department = request.args.get("department")
    status = request.args.get("status")
    query = "SELECT * FROM work_items WHERE 1=1"
    params = []
    if department:
        query += " AND department = ?"; params.append(department)
    if status:
        query += " AND status = ?"; params.append(status)
    query += " ORDER BY due_date"
    with db() as conn:
        return jsonify([dict(r) for r in conn.execute(query, params)])


@app.route("/api/items", methods=["POST"])
def create_item():
    data = request.get_json(force=True)
    with db() as conn:
        cur = conn.execute(
            "INSERT INTO work_items (client_name, department, status, assigned_to, due_date) VALUES (?,?,?,?,?)",
            (data["client_name"], data["department"], data.get("status", "Pending"),
             data.get("assigned_to"), data.get("due_date")),
        )
        item_id = cur.lastrowid
    return jsonify({"id": item_id}), 201


@app.route("/api/items/<int:item_id>", methods=["PATCH"])
def update_status(item_id):
    status = request.get_json(force=True)["status"]
    with db() as conn:
        conn.execute("UPDATE work_items SET status = ? WHERE id = ?", (status, item_id))
    return jsonify({"ok": True})


@app.route("/api/summary")
def summary():
    with db() as conn:
        rows = conn.execute(
            "SELECT status, COUNT(*) AS total FROM work_items GROUP BY status").fetchall()
        delayed = conn.execute(
            "SELECT COUNT(*) FROM work_items WHERE status != 'Completed' AND due_date < DATE('now')"
        ).fetchone()[0]
    return jsonify({"by_status": {r["status"]: r["total"] for r in rows}, "delayed": delayed})


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
