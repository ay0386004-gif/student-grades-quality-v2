import os
from flask import Flask, render_template, request, redirect, url_for, flash
from dotenv import load_dotenv
from src.student_manager import StudentManager

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("FLASK_SECRET_KEY is missing!")

manager = StudentManager()


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        student_id = request.form.get("student_id")
        name = request.form.get("name")
        course = request.form.get("course")

        try:
            grade = float(request.form.get("grade"))
            manager.add_student(student_id, name, course, grade)
            flash("تمت إضافة الطالب بنجاح!", "success")
        except (ValueError, TypeError) as error:
            flash(str(error), "danger")

        return redirect(url_for("index"))

    students = manager.get_all_students()
    stats = manager.calculate_stats()

    return render_template(
        "index.html",
        students=students,
        stats=stats
    )


if __name__ == "__main__":
    app.run(
        debug=os.getenv("FLASK_DEBUG") == "1",
        port=5000
    )
