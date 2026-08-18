CREATE DATABASE IF NOT EXISTS attendance_db;
USE attendance_db;

CREATE TABLE IF NOT EXISTS employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    department VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT NOT NULL,
    attendance_date DATE NOT NULL,
    status ENUM('Present','Absent','Late') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (employee_id) REFERENCES employees(id)
);

INSERT IGNORE INTO employees (id, name, email, department)
VALUES
(1, 'Arun Kumar', 'arun@example.com', 'IT'),
(2, 'Priya Sharma', 'priya@example.com', 'HR');

INSERT INTO attendance (employee_id, attendance_date, status)
SELECT 1, CURDATE(), 'Present'
WHERE NOT EXISTS (
    SELECT 1 FROM attendance WHERE employee_id=1 AND attendance_date=CURDATE()
);
