from flask import Flask, redirect, request

app = Flask(__name__)

shifts = [
    {"employee": "Alex", "role": "Server", "day": "Friday", "shift": "Dinner"}
]
employees = [
    {"name": "Alex", "roles": "Server, Host"}
]

@app.route("/", methods=["GET"])
def home():
    rows = "".join(
        f"<li><strong>{s['day']}</strong>: {s['employee']} ({s['role']}) | {s['shift']} "
        f"<a href='/delete/{i}'>[Remove]</a></li>"
        for i, s in enumerate(shifts)
    )
    return f"""
    <h1>Restaurant Shift Scheduler</h1>
    <form method="POST" action="/add">
        <select name="employee">
            {''.join(f'<option>{e["name"]}</option>' for e in employees)}
        </select>
        <select name="role">
            <option>Server</option>
            <option>Bartender</option>
            <option>Line Cook</option>
            <option>Host</option>
            <option>Dishwasher</option>
        </select>
        <select name="day">
            <option>Monday</option>
            <option>Tuesday</option>
            <option>Wednesday</option>
            <option>Thursday</option>
            <option>Friday</option>
            <option>Saturday</option>
            <option>Sunday</option>
        </select>
        <select name="shift">
            <option>Lunch</option>
            <option>Dinner</option>
        </select>
        <button type="submit">Add Shift</button>
    </form>
    <ul>{rows}</ul>
    """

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

if __name__ == "__main__":
    app.run(debug=True)
