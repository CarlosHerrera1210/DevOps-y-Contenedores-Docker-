import os
from datetime import datetime

import pymysql
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "meviplast_user"),
    "password": os.getenv("DB_PASSWORD", "meviplast_pass"),
    "database": os.getenv("DB_NAME", "meviplast"),
    "cursorclass": pymysql.cursors.DictCursor,
}


def get_connection():
    return pymysql.connect(**DB_CONFIG)


@app.route("/")
def home():
    return jsonify(
        {
            "app": "MEVIPLAST API",
            "status": "online",
            "message": "Servicio interno disponible",
        }
    )


@app.route("/api/health")
def health():
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT DATABASE() AS database_name")
                row = cursor.fetchone()
        return jsonify(
            {
                "status": "ok",
                "service": "backend",
                "database": row["database_name"],
                "timestamp": datetime.utcnow().isoformat() + "Z",
            }
        )
    except Exception as exc:
        return jsonify({"status": "error", "detail": str(exc)}), 500


@app.route("/api/productos")
def productos():
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id, nombre, categoria, stock, estado FROM productos ORDER BY id"
            )
            rows = cursor.fetchall()
    return jsonify(rows)


@app.route("/api/ordenes")
def ordenes():
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id, cliente, producto, cantidad, estado FROM ordenes ORDER BY id"
            )
            rows = cursor.fetchall()
    return jsonify(rows)


@app.route("/api/contacto", methods=["POST"])
def contacto():
    data = request.get_json(silent=True) or {}
    return jsonify(
        {
            "status": "recibido",
            "nombre": data.get("nombre", "Visitante"),
            "mensaje": "Solicitud recibida correctamente",
        }
    ), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
