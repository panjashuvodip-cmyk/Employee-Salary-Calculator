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
- Automated tests for employee validation, salary calculations and the web form

## Team contribution plan

| Team member | File(s) | Responsibility |
| --- | --- | --- |
| Sumanta Das (Member 1) | `employee.py` | Collecting and validating employee details |
| Subhadip Panja (Member 2) | `salary.py` | Allowance, overtime, deduction, gross salary and net salary calculations |
| Sourav Mondal (Member 3) | `app.py`, `templates/index.html` | Flask application, browser form, displaying results and integrating the modules |

Each member should understand, test, and commit their own actual work using their own GitHub account. Contributions should be based on meaningful work, not artificial line-count padding.

## Example salary rules
- HRA: 20% of basic salary
- Medical allowance: 10% of basic salary
- Other allowance: 5% of basic salary
- PF deduction: 12% of basic salary
- Other deduction: 3% of basic salary
- Overtime: ₹250 per hour

These are example project rules and should be adjusted to match an employer's actual payroll policy.

## Requirements
- Python 3.9 or newer
- Flask (listed in `requirements.txt`)

## Run locally in VS Code
1. Clone or download this repository.
2. Open the project folder in VS Code.
3. (Recommended) Create a virtual environment: `python -m venv .venv`
4. On Windows, activate it: `.venv\\Scripts\\activate`
5. Install dependencies: `python -m pip install -r requirements.txt`
6. Start the application: `python app.py`
7. Open `http://127.0.0.1:5000` in your browser. Keep the terminal running.

## Run tests
From the project root folder, run:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions also runs the tests automatically when changes are pushed to `main` or a pull request is opened.

## Project structure
```
Employee-Salary-Calculator/
├── .github/
│   └── workflows/
│       └── python-tests.yml
├── templates/
│   └── index.html
├── tests/
│   └── test_salary_calculator.py
├── app.py
├── employee.py
├── salary.py
├── requirements.txt
├── .gitignore
└── README.md
```
