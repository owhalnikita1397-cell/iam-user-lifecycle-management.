
# IAM User Lifecycle Management Lab
# Phase 1: Employee onboarding simulation

# Define which role belongs to each department
ALLOWED_DEPARTMENTS = {
    "IT": "IT_User",
    "HR": "HR_User",
    "Finance": "Finance_User",
}


def onboard_employee(employee_id, name, department, status):
    # Check that the employee ID is provided
    if not employee_id.strip():
        return "ERROR: Employee ID is required."

    # Only active employees can receive access
    if status != "Active":
        return "DENIED: Employee is not active."

    # Check whether the department is approved
    if department not in ALLOWED_DEPARTMENTS:
        return "DENIED: Unknown department."

    # Assign the role associated with the department
    role = ALLOWED_DEPARTMENTS[department]

    return (
        f"SUCCESS: {name} onboarded. "
        f"Employee ID: {employee_id}. "
        f"Role assigned: {role}."
    )


# Run a sample onboarding request
if __name__ == "__main__":
    result = onboard_employee(
        "E1001",
        "Alex Demo",
        "IT",
        "Active"
    )
    print(result)
