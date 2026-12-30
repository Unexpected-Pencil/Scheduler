from flask import Flask, redirect, render_template, request

app = Flask(__name__)

shifts = [
    {"employee": "Alex", "role": "Server", "day": "Friday", "shift": "Dinner"}
]
employees = [
    {"name": "Alex", "role": "Server"}
]

@app.route("/")
def home():
    return render_template("schedule.html", employees=employees, shifts=shifts)


@app.route("/add", methods=["POST"])
def add_shift():
    shifts.append({
        "employee": request.form["employee"],
        "role": request.form["role"],
        "day": request.form["day"],
        "shift": request.form["shift"]
    })
    return redirect("/")

@app.route("/delete/<int:index>")
def delete_shift(index):
    if 0 <= index < len(shifts):
        shifts.pop(index)
    return redirect("/")

@app.route("/employees")
def manage_employees():
    return render_template("employees.html", employees=employees)

@app.route("/employees/add", methods=["POST"])
def add_employee():
    employees.append({
        "name": request.form["name"],
        "role": request.form["role"]
    })
    return redirect("/employees")

@app.route("/employees/delete/<int:index>")
def delete_employee(index):
    if 0 <= index < len(employees):
        employees.pop(index)
    return redirect("/employees")


if __name__ == "__main__":
    app.run(debug=True)
