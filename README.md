# Employee Salary Calculator

A beginner-friendly Python Flask project that calculates an employee's salary and displays a salary statement in a web browser.

## Features
- Employee name, ID and designation input
- Basic salary and overtime input
- HRA, medical and other allowance calculations
- PF and other deduction calculations
- Gross salary and net salary summary
- Responsive browser interface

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
3. Install Flask:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the app:
   ```bash
   python app.py
   ```
5. Open http://127.0.0.1:5000 in your browser.

## Project structure
```
Employee-Salary-Calculator/
├── app.py
├── requirements.txt
├── README.md
└── templates/
    └── index.html
```
