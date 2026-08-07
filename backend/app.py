from flask import Flask, jsonify
import mysql.connector
import os

app = Flask(__name__)

# get's the database informations from environment variables
db_config = {
    "host": os.environ.get("DB_HOST", "labdatabase"),
    "user": os.environ.get("DB_USER", "root"),
    "password": os.environ.get("DB_PASSWORD", "123456"),
    "database": os.environ.get("DB_NAME", "appdb")
}


@app.route("/")
def home():
    return jsonify({
        "message": "Backend container is running",
        "status": "OK"
    })


@app.route("/db-test")
def db_test():
    try:
        connection = mysql.connector.connect(**db_config)

        cursor = connection.cursor()
        cursor.execute("SELECT VERSION()")

        version = cursor.fetchone()

        cursor.close()
        connection.close()

        return jsonify({
            "database": "connected",
            "mysql_version": version[0]
        })

    except Exception as e:
        return jsonify({
            "database": "failed",
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )
