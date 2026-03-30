import sqlite3


def top_departments(db_path):
    """
    Returns the top 3 departments by total salary expenditure.

    SQL concepts: JOIN, GROUP BY, SUM, ORDER BY, LIMIT

    Args:
        db_path (str): Path to the SQLite database file.

    Returns:
        list[tuple]: [(dept_name, total_salary), ...] sorted descending by total salary.
    """
    query = """
        SELECT
            d.name        AS dept_name,
            SUM(e.salary) AS total_salary
        FROM employees e
        JOIN departments d ON e.dept_id = d.dept_id
        GROUP BY d.dept_id, d.name
        ORDER BY total_salary DESC
        LIMIT 3
    """
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(query)
        return cursor.fetchall()


def employees_with_projects(db_path):
    """
    Returns all employee-project pairs for employees assigned to at least one project.

    SQL concepts: INNER JOIN across three tables (employees → project_assignments → projects)

    Args:
        db_path (str): Path to the SQLite database file.

    Returns:
        list[tuple]: [(employee_name, project_name), ...]
    """
    query = """
        SELECT
            e.name AS employee_name,
            p.name AS project_name
        FROM employees e
        INNER JOIN project_assignments pa ON e.emp_id = pa.emp_id
        INNER JOIN projects p             ON pa.project_id = p.project_id
        ORDER BY e.name, p.name
    """
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(query)
        return cursor.fetchall()


def salary_rank_by_department(db_path):
    """
    Returns each employee's salary rank within their department using a window function.

    SQL concepts: RANK() OVER (PARTITION BY ... ORDER BY ...)

    Args:
        db_path (str): Path to the SQLite database file.

    Returns:
        list[tuple]: [(employee_name, dept_name, salary, rank), ...]
                     ordered by department name then rank.
    """
    query = """
        SELECT
            e.name AS employee_name,
            d.name AS dept_name,
            e.salary,
            RANK() OVER (
                PARTITION BY e.dept_id
                ORDER BY e.salary DESC
            ) AS rank
        FROM employees e
        JOIN departments d ON e.dept_id = d.dept_id
        ORDER BY d.name, rank
    """
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(query)
        return cursor.fetchall()


if __name__ == "__main__":
    DB_PATH = "drill.db"

    print("=" * 50)
    print("Task 1 — Top 3 Departments by Total Salary")
    print("=" * 50)
    for dept_name, total_salary in top_departments(DB_PATH):
        print(f"  {dept_name:<20} ${total_salary:,.2f}")

    print()
    print("=" * 50)
    print("Task 2 — Employees with Projects")
    print("=" * 50)
    for employee_name, project_name in employees_with_projects(DB_PATH):
        print(f"  {employee_name:<20} → {project_name}")

    print()
    print("=" * 50)
    print("Task 3 — Salary Rank by Department")
    print("=" * 50)
    for employee_name, dept_name, salary, rank in salary_rank_by_department(DB_PATH):
        print(f"  Rank {rank} | {employee_name:<20} | {dept_name:<20} | ${salary:,.2f}")
