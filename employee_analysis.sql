-- Employee Performance and Salary Analysis
-- SQLite-compatible setup script

PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS performance;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS departments;

CREATE TABLE departments (
    department_id INTEGER PRIMARY KEY,
    department_name TEXT,
    location TEXT
);

CREATE TABLE employees (
    employee_id INTEGER PRIMARY KEY,
    employee_name TEXT,
    department_id INTEGER,
    manager_id INTEGER,
    salary REAL,
    experience INTEGER,
    FOREIGN KEY (department_id) REFERENCES departments(department_id)
);

CREATE TABLE performance (
    performance_id INTEGER PRIMARY KEY,
    employee_id INTEGER,
    rating REAL,
    projects_completed INTEGER,
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id)
);

INSERT INTO departments VALUES
(1, 'IT', 'Chennai'),
(2, 'HR', 'Madurai'),
(3, 'Finance', 'Coimbatore'),
(4, 'Marketing', 'Trichy'),
(5, 'Sales', 'Salem');

INSERT INTO employees VALUES
(101, 'Arun', 1, NULL, 65000, 5),
(102, 'Priya', 1, 101, 45000, 3),
(103, 'Rahul', 2, NULL, 55000, 6),
(104, 'Divya', 2, 103, 35000, 2),
(105, 'Karthik', 3, NULL, 60000, 5),
(106, 'Sneha', 3, 105, 40000, 3),
(107, 'Vijay', 1, 101, 50000, 4),
(108, 'Anitha', 4, NULL, 42000, 3),
(109, 'Manoj', 4, 108, 30000, 1),
(110, 'Keerthana', 5, NULL, 48000, 4),
(111, 'Suresh', 5, 110, 32000, 2),
(112, 'Meena', 1, 101, 70000, 7);

INSERT INTO performance VALUES
(201, 101, 4.8, 12),
(202, 102, 4.2, 8),
(203, 103, 4.5, 10),
(204, 104, 3.8, 5),
(205, 105, 4.7, 11),
(206, 106, 4.0, 7),
(207, 107, 4.3, 9),
(208, 108, 4.1, 6),
(209, 109, 3.5, 3),
(210, 110, 4.6, 10),
(211, 111, 3.9, 4),
(212, 112, 4.9, 15);
