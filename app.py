import os
import sqlite3

from flask import Flask, render_template, request, redirect, url_for
from taskValidator import TaskValidator

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, 'tasks.sqlite')
app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')

@app.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "GET":
        return render_template("create.html", values={}, error=False)
    if request.method == "POST":
        tv = TaskValidator()
        is_valid, error_text  = tv.validate(request.form["title"], request.form["subject"], request.form["description"])
        if is_valid:
            conn = sqlite3.connect(DATABASE)
            conn.execute("INSERT INTO tasks (title, subject, description) VALUES (?, ?, ?)",
                         (request.form["title"], request.form["subject"], request.form["description"]))
            conn.commit()
            conn.close()
        return render_template("create.html", values=request.form, is_valid=is_valid, error_text=error_text)

@app.route("/detail", methods=["GET"])
def select():
    conn = sqlite3.connect(DATABASE)
    rows = []
    for r in conn.execute("SELECT * FROM tasks"):
        rows.append(r)
    conn.close()
    return rows




@app.errorhandler(404)
def not_found(e):
    return render_template("404error.html"), 404

if __name__ == '__main__':
    app.run()
