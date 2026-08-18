from flask import Flask, jsonify, request, render_template
import mysql.connector
import os
from datetime import date

app = Flask(__name__, template_folder="../frontend/templates", static_folder="../frontend/static")

def get_db():
    return mysql.connector.connect(
        host=os.getenv("DATABASE_HOST", "database"),
        user=os.getenv("DATABASE_USER", "attendance"),
        password=os.getenv("DATABASE_PASSWORD", "attendance123"),
        database=os.getenv("DATABASE_NAME", "attendance_db")
    )

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/employees", methods=["GET", "POST"])
def employees():
    db = get_db()
    cur = db.cursor(dictionary=True)
    if request.method == "POST":
        data = request.get_json()
        cur.execute(
            "INSERT INTO employees (name, email, department) VALUES (%s,%s,%s)",
            (data["name"], data["email"], data["department"])
        )
        db.commit()
        employee_id = cur.lastrowid
        cur.close()
        db.close()
        return jsonify({"message": "Employee added", "id": employee_id}), 201

    cur.execute("SELECT * FROM employees ORDER BY id DESC")
    rows = cur.fetchall()
    cur.close()
    db.close()
    return jsonify(rows)

@app.route("/api/attendance", methods=["GET", "POST"])
def attendance():
    db = get_db()
    cur = db.cursor(dictionary=True)
    if request.method == "POST":
        data = request.get_json()
        cur.execute(
            "INSERT INTO attendance (employee_id, attendance_date, status) VALUES (%s,%s,%s)",
            (data["employee_id"], data.get("attendance_date", str(date.today())), data["status"])
        )
        db.commit()
        cur.close()
        db.close()
        return jsonify({"message": "Attendance recorded"}), 201

    cur.execute("""
        SELECT a.id, e.name, e.department, a.attendance_date, a.status
        FROM attendance a JOIN employees e ON a.employee_id=e.id
        ORDER BY a.attendance_date DESC, a.id DESC
    """)
    rows = cur.fetchall()
    cur.close()
    db.close()
    return jsonify(rows)

@app.route("/api/analytics")
def analytics():
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT COUNT(*) AS total_employees FROM employees")
    total = cur.fetchone()["total_employees"]
    cur.execute("SELECT COUNT(*) AS present_today FROM attendance WHERE attendance_date=CURDATE() AND status='Present'")
    present = cur.fetchone()["present_today"]
    cur.execute("SELECT COUNT(*) AS total_records FROM attendance")
    records = cur.fetchone()["total_records"]
    cur.execute("SELECT COUNT(*) AS present_records FROM attendance WHERE status='Present'")
    present_records = cur.fetchone()["present_records"]
    percentage = round((present_records / records) * 100, 2) if records else 0
    cur.close()
    db.close()
    return jsonify({
        "total_employees": total,
        "present_today": present,
        "attendance_percentage": percentage,
        "analytics_note": "AI-style workforce insight: attendance trends can be used to identify low-attendance patterns."
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
