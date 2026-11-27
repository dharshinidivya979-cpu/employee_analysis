from pathlib import Path
import sqlite3

project_dir = Path(__file__).resolve().parent
database_path = project_dir / "employee_analysis.db"

connection = sqlite3.connect(database_path)
connection.row_factory = sqlite3.Row
setup_sql = (project_dir / "employee_analysis.sql").read_text(encoding="utf-8")
connection.executescript(setup_sql)

def run(title, sql, limit=20):
    print(f"\n{title}")
    print("-" * 100)
    rows = connection.execute(sql).fetchall()
    if rows:
        print(" | ".join(rows[0].keys()))
        for row in rows[:limit]:
            print(" | ".join("NULL" if value is None else str(value) for value in row))
        if len(rows) > limit:
            print(f"... {len(rows) - limit} more rows")
    print(f"Rows: {len(rows)}")

run("Employees Above Average Salary", "SELECT * FROM employees WHERE salary > (SELECT AVG(salary) FROM employees)")
run("Highest-Paid Employee", "SELECT * FROM employees WHERE salary = (SELECT MAX(salary) FROM employees)")
run("Employees in Chennai or Madurai", "SELECT * FROM employees WHERE department_id IN (SELECT department_id FROM departments WHERE location IN ('Chennai', 'Madurai'))")
run("Salary Greater than Any HR Salary", "SELECT * FROM employees WHERE salary > (SELECT MIN(salary) FROM employees WHERE department_id = 2)")
run("Salary Greater than All HR Salaries", "SELECT * FROM employees WHERE salary > (SELECT MAX(salary) FROM employees WHERE department_id = 2)")
run("Employees Above Department Average", "SELECT * FROM employees e WHERE salary > (SELECT AVG(salary) FROM employees WHERE department_id = e.department_id)")
run("Highest-Paid Employee in Each Department", "SELECT * FROM employees e WHERE salary = (SELECT MAX(salary) FROM employees WHERE department_id = e.department_id)")
run("Salary and Company Average", "SELECT employee_name, salary, (SELECT AVG(salary) FROM employees) AS average_salary FROM employees")
run("Employee and Department Count", "SELECT employee_name, department_id, (SELECT COUNT(*) FROM employees e2 WHERE e2.department_id = e1.department_id) AS department_employee_count FROM employees e1")
run("Department Average Salary Summary", "SELECT * FROM (SELECT department_id, AVG(salary) AS average_salary FROM employees GROUP BY department_id) department_summary")
run("Departments With Average Above 45000", "SELECT * FROM (SELECT department_id, AVG(salary) AS average_salary FROM employees GROUP BY department_id) department_summary WHERE average_salary > 45000")
run("Departments That Have Employees", "SELECT * FROM departments d WHERE EXISTS (SELECT 1 FROM employees e WHERE e.department_id = d.department_id)")
run("Departments Without Employees", "SELECT * FROM departments d WHERE NOT EXISTS (SELECT 1 FROM employees e WHERE e.department_id = d.department_id)")
run("High-Salary CTE Above 45000", "WITH high_salary AS (SELECT * FROM employees WHERE salary > 45000) SELECT * FROM high_salary")
run("Multiple CTE - Salary and Performance", "WITH salary_data AS (SELECT department_id, AVG(salary) AS avg_salary FROM employees GROUP BY department_id), performance_data AS (SELECT employee_id, AVG(rating) AS avg_rating FROM performance GROUP BY employee_id) SELECT e.employee_name, e.salary, s.avg_salary, p.avg_rating FROM employees e JOIN salary_data s ON e.department_id = s.department_id JOIN performance_data p ON e.employee_id = p.employee_id")
run("Recursive Employee-Manager Hierarchy", "WITH RECURSIVE employee_hierarchy AS (SELECT employee_id, employee_name, manager_id, 1 AS hierarchy_level FROM employees WHERE manager_id IS NULL UNION ALL SELECT e.employee_id, e.employee_name, e.manager_id, eh.hierarchy_level + 1 FROM employees e JOIN employee_hierarchy eh ON e.manager_id = eh.employee_id) SELECT * FROM employee_hierarchy")
run("Subquery - Chennai Employees", "SELECT * FROM employees WHERE department_id IN (SELECT department_id FROM departments WHERE location = 'Chennai')")
run("JOIN - Chennai Employees", "SELECT e.employee_name, d.department_name FROM employees e JOIN departments d ON e.department_id = d.department_id WHERE d.location = 'Chennai'")

print("\nDatabase:", database_path)
connection.close()
