from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secretkey"

def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    conn = get_db_connection()
    questions = conn.execute("SELECT * FROM questions").fetchall()
    conn.close()

    if request.method == "POST":
        score = 0
        for q in questions:
            selected = request.form.get(str(q["id"]))
            if selected == q["answer"]:
                score += 1
        session["score"] = score
        return redirect(url_for("result"))

    return render_template("quiz.html", questions=questions)

@app.route("/result")
def result():
    score = session.get("score", 0)
    return render_template("result.html", score=score)

if __name__== "_main_":
    app.run(debug=True)
    from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello! Flask is running 🎉"

if __name__ == "_main_":
    app.run(debug=True)