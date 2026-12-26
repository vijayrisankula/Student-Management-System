from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


# =====================================
# DATABASE CONNECTION
# =====================================

def connect_db():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll TEXT NOT NULL,
            course TEXT NOT NULL
        )
    """)

    conn.commit()
    return conn


# =====================================
# HOME PAGE
# =====================================

@app.route("/")
def index():
    return render_template("index.html")


# =====================================
# ADD STUDENT PAGE
# =====================================

@app.route("/add-student")
def add_student_page():
    return render_template(
        "add_student.html",
        success=request.args.get("success")
    )


# =====================================
# ADD STUDENT
# =====================================

@app.route("/add", methods=["POST"])
def add():

    name = request.form.get("name", "").strip()
    roll = request.form.get("roll", "").strip()
    course = request.form.get("course", "").strip()

    if not name or not roll or not course:
        return "Please fill all student details!", 400

    conn = connect_db()

    conn.execute("""
        INSERT INTO students (name, roll, course)
        VALUES (?, ?, ?)
    """, (name, roll, course))

    conn.commit()
    conn.close()

    return redirect("/add-student?success=1")


# =====================================
# SEARCH STUDENT
# =====================================

@app.route("/search")
def search():

    name = request.args.get("name", "").strip()

    conn = connect_db()

    if name:
        students = conn.execute("""
            SELECT * FROM students
            WHERE LOWER(name) LIKE LOWER(?)
            ORDER BY id ASC
        """, ("%" + name + "%",)).fetchall()
    else:
        students = []

    conn.close()

    return render_template(
        "search_student.html",
        students=students,
        search_name=name,
        searched=bool(name),
        updated=request.args.get("updated"),
        deleted=request.args.get("deleted")
    )


# =====================================
# DASHBOARD
# =====================================

@app.route("/dashboard")
def dashboard():

    conn = connect_db()

    total_students = conn.execute(
        "SELECT COUNT(*) FROM students"
    ).fetchone()[0]

    total_courses = conn.execute(
        "SELECT COUNT(DISTINCT course) FROM students"
    ).fetchone()[0]

    latest_student = conn.execute("""
        SELECT name
        FROM students
        ORDER BY id DESC
        LIMIT 1
    """).fetchone()

    conn.close()

    return render_template(
        "dashboard.html",
        total_students=total_students,
        total_courses=total_courses,
        latest_student=latest_student
    )


# =====================================
# EDIT STUDENT
# =====================================

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):

    conn = connect_db()

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        roll = request.form.get("roll", "").strip()
        course = request.form.get("course", "").strip()

        if not name or not roll or not course:
            conn.close()
            return "Please fill all student details!", 400

        conn.execute("""
            UPDATE students
            SET name = ?, roll = ?, course = ?
            WHERE id = ?
        """, (name, roll, course, id))

        conn.commit()
        conn.close()

        return redirect("/search?updated=1")

    student = conn.execute("""
        SELECT * FROM students
        WHERE id = ?
    """, (id,)).fetchone()

    conn.close()

    if student is None:
        return "Student not found!", 404

    return render_template("edit.html", student=student)


# =====================================
# DELETE STUDENT
# =====================================

@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):

    conn = connect_db()

    conn.execute(
        "DELETE FROM students WHERE id = ?", (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/search?deleted=1")


# =====================================
# RUN APPLICATION
# =====================================

if __name__ == "__main__":
    app.run(debug=True)