CREATE DATABASE university_db;

USE university_db;

CREATE TABLE Departments(
	Dept_id INT PRIMARY KEY,
    Dept_name VARCHAR(50) UNIQUE NOT NULL,
    HOD VARCHAR(50)
    );
    
CREATE TABLE Student(
	Student_id INT PRIMARY KEY,
    Student_name VARCHAR(50) NOT NULL,
    Gender ENUM('Male','Female'),
    City VARCHAR(50),
    Dept_id INT,
    Admission_year INT,
    FOREIGN KEY (Dept_id)
		REFERENCES Departments(Dept_id)
    );
    
CREATE TABLE Courses(
	Course_id INT PRIMARY KEY,
    Course_name VARCHAR(50),
    Credits INT CHECK(Credits between 2 and 6)
    );

CREATE TABLE Enrollments(
	Enroll_id INT PRIMARY KEY,
    Student_id INT,
    Course_id INT,
    Marks INT CHECK(Marks BETWEEN 0 AND 100),
    FOREIGN KEY (Student_id)
		REFERENCES Student(Student_id),
    FOREIGN KEY (Course_id)
		REFERENCES Courses(Course_id)
    );
    
INSERT INTO Departments VALUES
(1, 'Computer Engineering', 'Dr Sharma'),
(2, 'IT', 'Dr Ajay'),
(3, 'DS', 'Dr Joe'),
(4, 'AIML', 'Dr Vijay'),
(5, 'MECH', 'Dr Viraj');
   
INSERT INTO Student VALUES
(101, 'Anil', 'Male', 'Mumbai', 1, 2023),
(102, 'Rahul', 'Male', 'Delhi', 1, 2023),
(103, 'Priya', 'Female', 'Pune', 2, 2022),
(104, 'Amit', 'Male', 'Mumbai', 1, 2024),
(105, 'Sneha', 'Female', 'Bangalore', 2, 2023);

INSERT INTO Courses VALUES
(1,'DBMS',4),
(2,'OS',4),
(3,'JAVA',4),
(4,'PYTHON',4),
(5,'C',4);

INSERT INTO Enrollments VALUES
(1,101,1,85),
(2,102,2,90),
(3,103,3,78),
(4,104,4,88),
(5,105,5,76);

SET FOREIGN_KEY_CHECKS=0;

TRUNCATE TABLE Departments;
TRUNCATE TABLE Student;
TRUNCATE TABLE Courses;
TRUNCATE TABLE Enrollments;

SET FOREIGN_KEY_CHECKS=1;

INSERT INTO Departments VALUES
(1, 'Computer Engineering', 'Dr Sharma'),
(2, 'IT', 'Dr Ajay'),
(3, 'DS', 'Dr Joe'),
(4, 'AIML', 'Dr Vijay'),
(5, 'MECH', 'Dr Viraj');

INSERT INTO Student VALUES
(101, 'Anil', 'Male', 'Mumbai', 1, 2023),
(102, 'Rahul', 'Male', 'Delhi', 1, 2023),
(103, 'Priya', 'Female', 'Pune', 2, 2022),
(104, 'Amit', 'Male', 'Mumbai', 1, 2024),
(105, 'Sneha', 'Female', 'Bangalore', 2, 2023),
(106, 'Rohit', 'Male', 'Chennai', 3, 2022),
(107, 'Neha', 'Female', 'Hyderabad', 4, 2024),
(108, 'Karan', 'Male', 'Pune', 5, 2023),
(109, 'Pooja', 'Female', 'Delhi', 3, 2022),
(110, 'Vikas', 'Male', 'Nagpur', 4, 2024),
(111, 'Riya', 'Female', 'Mumbai', 2, 2023),
(112, 'Arjun', 'Male', 'Nashik', 5, 2022),
(113, 'Kavya', 'Female', 'Pune', 1, 2024),
(114, 'Sahil', 'Male', 'Bangalore', 3, 2023),
(115, 'Meera', 'Female', 'Chennai', 4, 2022);

INSERT INTO Courses VALUES
(1, 'DBMS', 4),
(2, 'OS', 4),
(3, 'JAVA', 4),
(4, 'PYTHON', 4),
(5, 'C', 4),
(6, 'C++', 3),
(7, 'Data Structures', 5),
(8, 'Computer Networks', 4),
(9, 'Web Development', 3),
(10, 'Artificial Intelligence', 5),
(11, 'Machine Learning', 5),
(12, 'Cyber Security', 4),
(13, 'Cloud Computing', 3),
(14, 'Software Engineering', 4),
(15, 'Database Administration', 3);

INSERT INTO Enrollments VALUES
(1, 101, 1, 85),
(2, 102, 2, 90),
(3, 103, 3, 78),
(4, 104, 4, 88),
(5, 105, 5, 76),
(6, 106, 6, 82),
(7, 107, 7, 95),
(8, 108, 8, 72),
(9, 109, 9, 89),
(10, 110, 10, 91),
(11, 111, 11, 84),
(12, 112, 12, 79),
(13, 113, 13, 93),
(14, 114, 14, 87),
(15, 115, 15, 80);

SELECT * FROM Departments;
SELECT * FROM Student;
SELECT * FROM Courses;
SELECT * FROM Enrollments;



