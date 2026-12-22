# Employee Salary Calculator

A Python command-line program that calculates employee salaries and displays an itemized salary statement.

## Features

- Supports salary calculations for multiple employees.
- Takes employee name, employee ID, and designation.
- Accepts basic salary and overtime hours.
- Calculates HRA, medical allowance, and other allowances.
- Calculates overtime payment.
- Calculates PF and other deductions.
- Displays gross salary, total deductions, and net salary.
- Shows the total salary payable for all employees.
- Checks that required text fields and numeric inputs are valid.

## Salary calculation rules

| Component | Rule |
|---|---:|
| HRA | 20% of basic salary |
| Medical allowance | 10% of basic salary |
| Other allowance | 5% of basic salary |
| PF deduction | 12% of basic salary |
| Other deduction | 3% of basic salary |
| Overtime rate | ₹250 per hour |

These are example rates used by this program.

## Requirements

- Python 3

No external Python packages are required.

## How to run in VS Code

1. Install Python 3 on your computer.
2. Open the project folder in VS Code.
3. Open the terminal in VS Code.
4. Run the following command:

```bash
python salary_calculator.py
```

5. Enter the number of employees.
6. Enter each employee's details, basic salary, and overtime hours.
7. The program will display each salary statement and the total salary payable.

## Project structure

```
Employee-Salary-Calculator/
└── salary_calculator.py
└── README.md
```

## Author

Subhadip Panja
