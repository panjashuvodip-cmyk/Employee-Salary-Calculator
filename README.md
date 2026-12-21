# Employee Salary Calculator

A beginner-friendly Python Flask project that calculates an employee's salary and displays a salary statement in a web browser.

## Features
- Employee name, ID and designation input
- Basic salary and overtime input
- HRA, medical and other allowance calculations
- PF and other deduction calculations
- Gross salary and net salary summary
- Responsive browser interface
- Separate Python modules to make teamwork and maintenance easier

## Team contribution plan

The project is divided into three meaningful programming modules:

| Team member | File(s) | Responsibility |
| --- | --- | --- |
| Member 1 | `employee.py` | Collecting and validating employee details |
| Member 2 | `salary.py` | Allowance, overtime, deduction, gross salary and net salary calculations |
| Member 3 | `app.py`, `templates/index.html` | Flask application, browser form, displaying results and integrating the modules |

Each member should understand, test, and commit their own actual work using their own GitHub account. Contributions should be based on meaningful work, not artificial line-count padding.

## Salary rules
- HRA: 20% of basic salary
- Medical allowance: 10% of basic salary
- Other allowance: 5% of basic salary
- PF deduction: 12% of basic salary
- Other deduction: 3% of basic salary
- Overtime: ₹250 per hour

These are example project rules and should be adjusted to match an employer's actual payroll policy.

## Requirements
- Python 3.9 or newer
- Flask

## Run locally
1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the application:
   ```bash
   python app.py
   ```
5. Open http://127.0.0.1:5000 in your browser.

## Project structure
```
Employee-Salary-Calculator/
├── app.py
├── employee.py
├── salary.py
├── requirements.txt
├── README.md
└── templates/
    └── index.html
```
