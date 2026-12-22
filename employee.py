"""Employee details collection and validation.

Team Member 1: Sumanta Das — employee information and input validation.
"""


def get_employee_details(form_data):
    """Read and validate employee text fields from a submitted form."""
    name = form_data.get("name", "").strip()
    emp_id = form_data.get("emp_id", "").strip()
    designation = form_data.get("designation", "").strip()

    if not name or not emp_id or not designation:
        raise ValueError("Please complete all employee details.")

    return {
        "name": name,
        "emp_id": emp_id,
        "designation": designation,
    }
