from flask import Flask, render_template, request
from llm import generate_questions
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

if __name__ == "__main__":
    app.run(debug=True)
