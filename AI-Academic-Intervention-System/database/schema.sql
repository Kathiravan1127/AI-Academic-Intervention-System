
CREATE DATABASE IF NOT EXISTS academic_intervention;
USE academic_intervention;

CREATE TABLE students (
    student_id VARCHAR(20) PRIMARY KEY,
    student_name VARCHAR(100),
    data_source VARCHAR(50)
);

CREATE TABLE assessments (
    assessment_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20),
    topic VARCHAR(100),
    marks_obtained FLOAT,
    maximum_marks FLOAT,
    percentage FLOAT,
    FOREIGN KEY (student_id) REFERENCES students(student_id)
);

CREATE TABLE learning_gaps (
    gap_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20),
    topic VARCHAR(100),
    learning_status VARCHAR(50),
    FOREIGN KEY (student_id) REFERENCES students(student_id)
);

CREATE TABLE interventions (
    intervention_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20),
    topic VARCHAR(100),
    recommendation TEXT,
    status VARCHAR(30) DEFAULT 'Pending',
    FOREIGN KEY (student_id) REFERENCES students(student_id)
);
