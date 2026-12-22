"""Automated tests for the Employee Salary Calculator."""

import math
import unittest

from app import app
from employee import get_employee_details
from salary import calculate_salary


class EmployeeDetailsTests(unittest.TestCase):
    def test_valid_employee_details_are_returned(self):
        details = get_employee_details({
            "name": "Asha Das",
            "emp_id": "EMP101",
            "designation": "Developer",
        })
        self.assertEqual(details["name"], "Asha Das")
        self.assertEqual(details["emp_id"], "EMP101")
        self.assertEqual(details["designation"], "Developer")

    def test_missing_employee_detail_is_rejected(self):
        with self.assertRaises(ValueError):
            get_employee_details({
                "name": "Asha Das",
                "emp_id": "",
                "designation": "Developer",
            })


class SalaryCalculationTests(unittest.TestCase):
    def setUp(self):
        self.employee = {
            "name": "Asha Das",
            "emp_id": "EMP101",
            "designation": "Developer",
        }

    def test_salary_calculation(self):
        result = calculate_salary(self.employee, 20000, 2)
        self.assertAlmostEqual(result["hra"], 4000)
        self.assertAlmostEqual(result["medical"], 2000)
        self.assertAlmostEqual(result["other_allowance"], 1000)
        self.assertAlmostEqual(result["overtime_pay"], 500)
        self.assertAlmostEqual(result["gross_salary"], 27500)
        self.assertAlmostEqual(result["pf"], 2400)
        self.assertAlmostEqual(result["other_deduction"], 600)
        self.assertAlmostEqual(result["net_salary"], 24500)

    def test_zero_or_negative_basic_salary_is_rejected(self):
        for value in (0, -100, math.inf, math.nan):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    calculate_salary(self.employee, value, 0)

    def test_negative_or_non_finite_overtime_is_rejected(self):
        for value in (-1, math.inf, math.nan):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    calculate_salary(self.employee, 20000, value)


class FlaskPageTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_home_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Employee Salary Calculator", response.data)

    def test_salary_form_displays_result(self):
        response = self.client.post("/", data={
            "name": "Asha Das",
            "emp_id": "EMP101",
            "designation": "Developer",
            "basic_salary": "20000",
            "overtime_hours": "2",
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Salary statement", response.data)
        self.assertIn(b"24500.00", response.data)

    def test_invalid_salary_shows_error(self):
        response = self.client.post("/", data={
            "name": "Asha Das",
            "emp_id": "EMP101",
            "designation": "Developer",
            "basic_salary": "-5",
            "overtime_hours": "0",
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Basic salary must be a positive finite number.", response.data)


if __name__ == "__main__":
    unittest.main()
