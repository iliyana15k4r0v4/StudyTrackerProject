import os
import sqlite3

from flask import Flask, render_template, request, redirect, url_for
from taskValidator import TaskValidator

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, 'tasks.sqlite')
app = Flask(__name__)

def init_db():
    with open(os.path.join(BASE_DIR, "schemaTasks.sql")) as f:
        schema = f.read()
    conn = sqlite3.connect(DATABASE)
    conn.executescript(schema)
    conn.commit()
    conn.close()
@app.route('/')
def index():
    #return render_template('index.html')
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    tasks = conn.execute("SELECT * FROM tasks ORDER BY id").fetchall()
    conn.close()
    return render_template('index.html', tasks=tasks)
@app.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "GET":
        return render_template("create.html", values={}, error=False)
    if request.method == "POST":
        tv = TaskValidator()
        is_valid, error_text  = tv.validate(request.form["title"], request.form["subject"], request.form["description"])
        if is_valid:
            conn = sqlite3.connect(DATABASE)
            point=conn.execute("INSERT INTO tasks (title, subject, description) VALUES (?, ?, ?)",
                         (request.form["title"], request.form["subject"], request.form["description"]))
            conn.commit()
            conn.close()
            return redirect(url_for("detail", task_id=point.lastrowid))
        return render_template("create.html", values=request.form, is_valid=is_valid, error_text=error_text)

@app.route("/task/<int:task_id>", methods=["GET"])
def detail(task_id):
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    task = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    conn.close()
    if task is None:
        return render_template("404error.html"), 404
    return render_template("detail.html", task=task)

#@app.route("/detail", methods=["GET"])
#def select():
#   conn = sqlite3.connect(DATABASE)
#   rows = []
#    for r in conn.execute("SELECT * FROM tasks"):
#       rows.append(r)
#    conn.close()
#   return rows

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    conn = sqlite3.connect(DATABASE)
    conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))


@app.errorhandler(404)
def not_found(e):
    return render_template("404error.html"), 404

init_db()

if __name__ == '__main__':
    app.run()
