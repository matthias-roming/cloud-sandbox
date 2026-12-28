import os

from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)

@app.route("/")
def index():
    return jsonify({
        "service": os.getenv("APP_NAME", "Service Portal"),
        "environment": os.getenv("APP_ENV", "unknown"),
        "status": "Backend läuft"
    })

@app.route("/live")
def live():
    return jsonify({"status": "alive"}), 200

@app.route("/health")
def health():
    try:
        conn = psycopg2.connect(
            host=os.environ["DB_HOST"],
            port=os.environ["DB_PORT"],
            database=os.environ["POSTGRES_DB"],
            user=os.environ["POSTGRES_USER"],
            password=os.environ["POSTGRES_PASSWORD"]
        )
        cur = conn.cursor()
        cur.execute("SELECT 1;")
        cur.close()
        conn.close()
        return jsonify({"status": "healthy", "database": "connected"}), 200
    except Exception as error:
        return jsonify({
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(error)
        }), 500

app.run(host="0.0.0.0", port=8080)
