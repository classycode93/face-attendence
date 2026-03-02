from flask import Flask, render_template, request, redirect, url_for
import os
import subprocess
import csv

app = Flask(__name__)

ATTENDANCE_FOLDER = "attendance"


def calculate_attendance_percentage(name):
    total_days = 0
    present_days = 0

    if not os.path.exists(ATTENDANCE_FOLDER):
        return 0, 0, 0

    for file in os.listdir(ATTENDANCE_FOLDER):
        if file.endswith(".csv"):
            total_days += 1
            with open(os.path.join(ATTENDANCE_FOLDER, file), "r") as f:
                reader = csv.reader(f)
                next(reader, None)
                for row in reader:
                    if row and row[0].lower() == name.lower():
                        present_days += 1
                        break

    percentage = (present_days / total_days) * 100 if total_days > 0 else 0
    return present_days, total_days, round(percentage, 2)


@app.route("/")
def dashboard():
    return render_template("dashboard.html")


@app.route("/register", methods=["POST"])
def register():
    name = request.form["name"]
    subprocess.run(["python", "register.py", name])
    subprocess.run(["python", "train.py"])
    return redirect(url_for("dashboard"))


@app.route("/mark")
def mark_attendance():
    subprocess.run(["python", "recognize.py"])
    return redirect(url_for("dashboard"))


@app.route("/check", methods=["GET", "POST"])
def check_attendance():
    result = None
    if request.method == "POST":
        name = request.form["name"]
        present, total, percentage = calculate_attendance_percentage(name)
        result = {
            "name": name,
            "present": present,
            "total": total,
            "percentage": percentage
        }

    return render_template("check.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
