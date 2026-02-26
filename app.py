from flask import Flask, render_template, request
import sqlite3
import qrcode
import datetime

app = Flask(__name__)

# ---------- DATABASE SETUP ----------
def init_db():
    conn = sqlite3.connect("attendance.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS attendance
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  student_name TEXT,
                  date TEXT)''')
    conn.commit()
    conn.close()

init_db()


# ---------- HOME PAGE ----------
@app.route("/")
def index():
    return render_template("index.html")


# ---------- GENERATE QR CODE ----------
@app.route("/generate_qr")
def generate_qr():
    today = datetime.date.today().strftime("%Y-%m-%d")
    qr = qrcode.make(today)
    qr.save("static/class_qr.png")
    return "QR Code generated! Check static/class_qr.png"


# ---------- MARK ATTENDANCE ----------
@app.route("/mark_attendance", methods=["POST"])
def mark_attendance():
    student_name = request.form["name"]
    today = datetime.date.today().strftime("%Y-%m-%d")

    conn = sqlite3.connect("attendance.db")
    c = conn.cursor()
    c.execute(
        "INSERT INTO attendance (student_name, date) VALUES (?, ?)",
        (student_name, today)
    )
    conn.commit()
    conn.close()

    # SHOW STYLED SUCCESS PAGE
    return render_template(
        "attendance_success.html",
        name=student_name,
        date=today
    )


# ---------- VIEW ATTENDANCE ----------
@app.route("/view_attendance")
def view_attendance():
    conn = sqlite3.connect("attendance.db")
    c = conn.cursor()
    c.execute("SELECT * FROM attendance")
    records = c.fetchall()
    conn.close()

    return render_template("attendance.html", records=records)


# ---------- RUN APP ----------
if __name__ == "__main__":
    app.run(debug=True)