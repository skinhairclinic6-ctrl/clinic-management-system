from flask import Flask, jsonify, request
from flask_cors import CORS
import psycopg2
import os

app = Flask(__name__)
CORS(app)

# 🔥 DATABASE CONNECTION
def get_connection():
    return psycopg2.connect(
        host="db.fpofjgjqnlcojydqrrns.supabase.co",
        port="5432",
        database="postgres",
        user="postgres",
        password=os.getenv("Kalavathi@2002")  # set in hosting
    )

# ✅ GET DATA (for user page)
@app.route("/data")
def get_data():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM clinic_data WHERE id=1")
    row = cur.fetchone()

    cur.close()
    conn.close()

    if not row:
        return jsonify({"error": "No data found"})

    return jsonify({
        "doctor_name": row[1],
        "doctor_schedule": row[2],
        "doctor_hours": row[3],
        "tokens_left": row[4],
        "clinic_address": row[5],
        "clinic_hours": row[6],
        "emergency_phone": row[7],
        "whatsapp_number": row[8],
        "map_query": row[9]
    })

# ✅ ADMIN UPDATE
@app.route("/admin/update", methods=["POST"])
def update_data():
    data = request.get_json()

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE clinic_data SET
            doctor_name=%s,
            doctor_schedule=%s,
            doctor_hours=%s,
            tokens_left=%s,
            clinic_address=%s,
            clinic_hours=%s,
            emergency_phone=%s,
            whatsapp_number=%s,
            map_query=%s
        WHERE id=1
    """, (
        data.get("doctor_name"),
        data.get("doctor_schedule"),
        data.get("doctor_hours"),
        int(data.get("tokens_left")),
        data.get("clinic_address"),
        data.get("clinic_hours"),
        data.get("emergency_phone"),
        data.get("whatsapp_number"),
        data.get("map_query")
    ))

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"status": "success"})

# ROOT
@app.route("/")
def home():
    return "API Running 🚀"

if __name__ == "__main__":
    app.run(debug=True)