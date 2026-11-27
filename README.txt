Project Description:

This project manages employee and department information using multiple database tables. It helps an organisation retrieve employee details along with their department names, locations, managers, and salary information.

1: Create Database

CREATE DATABASE employee_join_project;

USE employee_join_project;

2: Create Tables
We need three tables:
- Employees
- Departments
- Projects

Table 1: Departments

CREATE TABLE departments (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(50),
    location VARCHAR(50)
);

Table 2: Employees

CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    employee_name VARCHAR(100),
    department_id INT,
    manager_id INT,
    salary DECIMAL(10,2),
    FOREIGN KEY (department_id)
    REFERENCES departments(department_id)
);

Table 3: Projects

CREATE TABLE projects (
    project_id INT PRIMARY KEY,
    project_name VARCHAR(100),
    employee_id INT,
    budget DECIMAL(12,2)
);

3: Insert Sample Data

Departments

INSERT INTO departments VALUES
(1, 'IT', 'Chennai'),
(2, 'HR', 'Madurai'),
(3, 'Finance', 'Coimbatore'),
(4, 'Marketing', 'Trichy'),
(5, 'Sales', 'Salem');

Employees

INSERT INTO employees VALUES
(101, 'Arun', 1, NULL, 60000),
(102, 'Priya', 1, 101, 45000),
(103, 'Rahul', 2, NULL, 50000),
(104, 'Divya', 2, 103, 35000),
(105, 'Karthik', 3, NULL, 55000),
(106, 'Sneha', 3, 105, 40000),
(107, 'Vijay', 1, 101, 48000),
(108, 'Anitha', 4, NULL, 42000),
(109, 'Manoj', NULL, NULL, 30000);

Projects

INSERT INTO projects VALUES
(201, 'Website Development', 101, 200000),
(202, 'Mobile Application', 102, 150000),
(203, 'Employee Portal', 103, 100000),
(204, 'Financial Dashboard', 105, 180000),
(205, 'Marketing Website', 108, 120000),
(206, 'Database Management', 107, 90000),
(207, 'Cloud Migration', 101, 250000);

4: INNER JOIN

Meaning: Returns only matching records from both tables.
Example: Display employee names with department names.

SELECT
    e.employee_id,
    e.employee_name,
    d.department_name
FROM employees e
INNER JOIN departments d
ON e.department_id = d.department_id;

Expected Output:

employee_id	employee_name	department_name
101		Arun		IT
102		Priya		IT
103		Rahul		HR
104		Divya		HR
105		Karthik		Finance
106		Sneha		Finance
107		Vijay		IT
108		Anitha		Marketing


Manoj is not displayed because he doesn't belong to a matching department.

5: LEFT JOIN
Meaning: Returns all records from the left table and matching records from the right table.

SELECT
    e.employee_name,
    d.department_name
FROM employees e
LEFT JOIN departments d
ON e.department_id = d.department_id;

Expected Output:
Manoj will also appear, but his department name will be NULL.

6: RIGHT JOIN
Meaning: Returns all records from the right table and matching records from the left table.

SELECT
    e.employee_name,
    d.department_name
FROM employees e
RIGHT JOIN departments d
ON e.department_id = d.department_id;

Expected Output:

The Sales department will also appear, even though no employee belongs to it.

7: FULL OUTER JOIN
MySQL does not directly support FULL OUTER JOIN.

We can achieve the result using LEFT JOIN and RIGHT JOIN with UNION.

SELECT
    e.employee_name,
    d.department_name
FROM employees e
LEFT JOIN departments d
ON e.department_id = d.department_id

UNION

SELECT
    e.employee_name,
    d.department_name
FROM employees e
RIGHT JOIN departments d
ON e.department_id = d.department_id;

This returns matching and unmatched records from both tables.

8: CROSS JOIN
Meaning: Combines every row from the first table with every row from the second table.

SELECT
    e.employee_name,
    d.department_name
FROM employees e
CROSS JOIN departments d;

Here, 9 employees × 5 departments = 45 records.

9: SELF JOIN
Meaning: A table joins with itself.

Example: Display employees and their managers.

SELECT
    e.employee_name AS Employee,
    m.employee_name AS Manager
FROM employees e
LEFT JOIN employees m
ON e.manager_id = m.employee_id;

10: JOIN with WHERE
Find employees working in the IT department.

SELECT
    e.employee_name,
    d.department_name,
    e.salary
FROM employees e
INNER JOIN departments d
ON e.department_id = d.department_id
WHERE d.department_name = 'IT';

Find employees earning more than ₹40,000.

SELECT
    e.employee_name,
    d.department_name,
    e.salary
FROM employees e
INNER JOIN departments d
ON e.department_id = d.department_id
WHERE e.salary > 40000;

11: JOIN with GROUP BY
Find the number of employees in each department.

SELECT
    d.department_name,
    COUNT(e.employee_id) AS total_employees
FROM departments d
LEFT JOIN employees e
ON d.department_id = e.department_id
GROUP BY d.department_name;

Find total salary expenditure for each department.

SELECT
    d.department_name,
    SUM(e.salary) AS total_salary
FROM departments d
LEFT JOIN employees e
ON d.department_id = e.department_id
GROUP BY d.department_name;

12: JOIN with HAVING
Find departments having more than one employee.

SELECT
    d.department_name,
    COUNT(e.employee_id) AS total_employees
FROM departments d
LEFT JOIN employees e
ON d.department_id = e.department_id
GROUP BY d.department_name
HAVING COUNT(e.employee_id) > 1;

13: Joining Multiple Tables
Display employee names, department names, and project names.

SELECT
    e.employee_name,
    d.department_name,
    p.project_name
FROM employees e
INNER JOIN departments d
ON e.department_id = d.department_id
INNER JOIN projects p
ON e.employee_id = p.employee_id;

14: JOIN with Aggregate Functions
Find the total project budget assigned to each employee.

SELECT
    e.employee_name,
    SUM(p.budget) AS total_project_budget
FROM employees e
LEFT JOIN projects p
ON e.employee_id = p.employee_id
GROUP BY e.employee_id, e.employee_name;

Find employees working on more than one project.

SELECT
    e.employee_name,
    COUNT(p.project_id) AS total_projects
FROM employees e
INNER JOIN projects p
ON e.employee_id = p.employee_id
GROUP BY e.employee_id, e.employee_name
HAVING COUNT(p.project_id) > 1;

15: UNION vs JOIN

JOIN					      UNION
Combines columns from multiple tables.	      Combines rows from multiple SELECT results.
Uses related columns.			      Requires compatible column counts and types.
Displays related information.		      Combines similar datasets.


JOIN Example

SELECT e.employee_name, d.department_name
FROM employees e
JOIN departments d
ON e.department_id = d.department_id;

UNION Example

SELECT employee_name AS name
FROM employees

UNION

SELECT department_name AS name
FROM departments;



