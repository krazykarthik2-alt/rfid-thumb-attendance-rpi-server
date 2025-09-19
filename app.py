from flask import Flask, render_template
import sqlite3

app = Flask(__name__)
DB_FILE = "attendance.db"

def get_logs():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("""
        SELECT logs.timestamp, users.name, logs.status, logs.photo_path
        FROM logs
        JOIN users ON logs.user_id = users.id
        ORDER BY logs.timestamp DESC
        LIMIT 20
    """)
    rows = cur.fetchall()
    conn.close()
    return rows

@app.route("/")
def index():
    return render_template("index.html", logs=get_logs())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
