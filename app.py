from flask import Flask, render_template, request, Response
from llm import generate_questions
import csv
from database import create_table, get_connection

app = Flask(__name__)
create_table()

@app.route("/", methods=["GET", "POST"])
def home():
    questions = None

    if request.method == "POST":
        role = request.form["role"]
        difficulty = request.form["difficulty"]

        questions = generate_questions(role, difficulty)

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO question_sets (role, difficulty, questions) VALUES (?, ?, ?)",
            (role, difficulty, questions)
        )

        conn.commit()
        conn.close()

    return render_template("index.html", questions=questions)
@app.route("/saved")
def saved():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM question_sets")
    data = cursor.fetchall()

    conn.close()
    return render_template("saved.html", data=data)

@app.route("/view/<int:id>")
def view(id):
    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute("SELECT role, difficulty, questions FROM question_sets WHERE id=?", (id,))
    row = cursor.fetchone()

    conn.close()
    return render_template(
        "view.html",
        role=row[0],
        difficulty=row[1],
        questions=row[2]
    )
    
@app.route("/export/<int:id>")
def export(id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT role, difficulty, questions FROM question_sets WHERE id=?", (id,))
    row = cursor.fetchone()
    conn.close()

    def generate():
        yield "Role,Difficulty,Questions\n"
        yield f"{row[0]},{row[1]},\"{row[2]}\""

    return Response(
        generate(),
        mimetype="text/csv",
        headers={"Content-Disposition": f"attachment;filename=questions_{id}.csv"}
    )

if __name__ == "__main__":
    app.run(debug=True)
