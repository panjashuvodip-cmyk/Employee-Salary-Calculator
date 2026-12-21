"""Flask web application for the Employee Salary Calculator.

Team Member 3: web form, route handling, and integration of project modules.
"""

import math

from flask import Flask, render_template, request

from employee import get_employee_details
from salary import calculate_salary

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None

    if request.method == "POST":
        try:
            employee = get_employee_details(request.form)
            basic_salary = float(request.form.get("basic_salary", ""))
            overtime_hours = float(request.form.get("overtime_hours", "0"))

            if not math.isfinite(basic_salary) or not math.isfinite(overtime_hours):
                raise ValueError("Please enter finite numeric values.")

            result = calculate_salary(employee, basic_salary, overtime_hours)
        except ValueError as exc:
            error = str(exc)
        except (TypeError, OverflowError):
            error = "Please enter valid numeric salary values."

    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    # Open http://127.0.0.1:5000 after starting the server.
    app.run(host="127.0.0.1", port=5000, debug=False)
