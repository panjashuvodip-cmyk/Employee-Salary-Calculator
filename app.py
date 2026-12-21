from flask import Flask, render_template, request

app = Flask(__name__)

# Salary percentages and overtime rate
HRA_PERCENT = 20
MEDICAL_PERCENT = 10
OTHER_ALLOWANCE_PERCENT = 5
PF_PERCENT = 12
OTHER_DEDUCTION_PERCENT = 3
OVERTIME_HOURLY_RATE = 250


def calculate_salary(name, emp_id, designation, basic_salary, overtime_hours):
    """Calculate allowances, deductions, gross salary and net salary."""
    hra = basic_salary * HRA_PERCENT / 100
    medical = basic_salary * MEDICAL_PERCENT / 100
    other_allowance = basic_salary * OTHER_ALLOWANCE_PERCENT / 100
    overtime_pay = overtime_hours * OVERTIME_HOURLY_RATE

    pf = basic_salary * PF_PERCENT / 100
    other_deduction = basic_salary * OTHER_DEDUCTION_PERCENT / 100

    gross_salary = (
        basic_salary + hra + medical + other_allowance + overtime_pay
    )
    total_deductions = pf + other_deduction
    net_salary = max(0, gross_salary - total_deductions)

    return {
        "name": name,
        "emp_id": emp_id,
        "designation": designation,
        "basic_salary": basic_salary,
        "hra": hra,
        "medical": medical,
        "other_allowance": other_allowance,
        "overtime_hours": overtime_hours,
        "overtime_pay": overtime_pay,
        "gross_salary": gross_salary,
        "pf": pf,
        "other_deduction": other_deduction,
        "total_deductions": total_deductions,
        "net_salary": net_salary,
    }


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None

    if request.method == "POST":
        try:
            name = request.form.get("name", "").strip()
            emp_id = request.form.get("emp_id", "").strip()
            designation = request.form.get("designation", "").strip()
            basic_salary = float(request.form.get("basic_salary", ""))
            overtime_hours = float(request.form.get("overtime_hours", "0"))

            if not name or not emp_id or not designation:
                raise ValueError("Please complete all employee details.")
            if basic_salary <= 0 or overtime_hours < 0:
                raise ValueError("Basic salary must be positive and overtime cannot be negative.")

            result = calculate_salary(
                name, emp_id, designation, basic_salary, overtime_hours
            )
        except (ValueError, TypeError):
            error = "Please enter valid details and numeric salary values."

    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    # Open http://127.0.0.1:5000 in your browser after starting the server.
    app.run(host="127.0.0.1", port=5000, debug=False)
