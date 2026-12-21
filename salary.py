"""Salary calculations for the Employee Salary Calculator.

Team Member 2: allowances, deductions, and salary statement calculations.
"""

HRA_PERCENT = 20
MEDICAL_PERCENT = 10
OTHER_ALLOWANCE_PERCENT = 5
PF_PERCENT = 12
OTHER_DEDUCTION_PERCENT = 3
OVERTIME_HOURLY_RATE = 250


def calculate_salary(employee, basic_salary, overtime_hours):
    """Return a complete salary statement for one employee."""
    if basic_salary <= 0:
        raise ValueError("Basic salary must be greater than zero.")
    if overtime_hours < 0:
        raise ValueError("Overtime hours cannot be negative.")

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
        **employee,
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
