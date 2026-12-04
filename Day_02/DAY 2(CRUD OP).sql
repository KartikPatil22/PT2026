USE university_db;

#Create Operation
INSERT INTO Student VALUES
(116,'Raj','Male','Thane',1,2026);

#Read oeration
SELECT *FROM Student;

SELECT *FROM Student
WHERE Student_name = 'Rahul';

#Update Operation
UPDATE Student 
SET City = 'Mumbai'
WHERE Student_id = 116;

#Delete Operation
DELETE FROM Student
WHERE Student_id = 116;

#Order By
SELECT * FROM Student
ORDER BY Student_name;

#joins
#inner join
select s.Student_name,
		d.Dept_name
from Student s
inner join Departments d
on s.Dept_id=d.Dept_id;

#left join
select s.Student_name,
		d.Dept_name
from Student s
left join Departments d
on s.Dept_id=d.Dept_id;

#right join
select s.Student_name,
		d.Dept_name
from Student s
right join Departments d
on s.Dept_id=d.Dept_id;

#multiple joins
SELECT s.Student_name,
	   c.course_name,
		e.Marks
FROM Student s
JOIN Enrollments e
ON s.Student_id = e.Student_id
JOIN Courses c
ON c.Course_id = e.Course_id;
-------------------------------
#PRACTICE
UPDATE Student
SET Admission_year = 2021
WHERE Student_id = 102;

SELECT *FROM Student
WHERE Admission_year = 2021;

SELECT *FROM Student
WHERE City = 'Mumbai';

SELECT *FROM Student
WHERE Student_name LIKE 'R%';

SELECT *FROM Student
WHERE Student_name LIKE 'K%';

SELECT Student_name FROM Student
WHERE Gender = 'Female';

SELECT COUNT(*) FROM  Student
WHERE Gender = 'Female';

SELECT * FROM Student
WHERE Gender = 'Female' and City = 'Mumbai';

#Arrange in desc order
SELECT * FROM Student
ORDER BY Student_name DESC;

SELECT * FROM Enrollments
ORDER BY Marks DESC;

#Highest marks
SELECT MAX(Marks)
FROM Enrollments;

#Lowest marks
SELECT MIN(Marks)
FROM Enrollments;

#Total marks
SELECT SUM(Marks)
FROM Enrollments;

#Average marks
SELECT AVG(Marks)
FROM Enrollments;

#Group By
SELECT Dept_id,
COUNT(*) AS Total_students
FROM Student
GROUP BY Dept_id;

SELECT Student_id,Dept_id FROM Student;

SELECT Course_id,
COUNT(*) AS Total_students
FROM Courses
GROUP BY Course_id;

#calculating avg marks from each course_id
SELECT Course_id,
AVG(Marks)
FROM Enrollments
GROUP BY Course_id;

SELECT City,
COUNT(*) AS Total_students
FROM Student
GROUP BY City;

SELECT Dept_id ,
COUNT(*) AS total_students
FROM Departments
GROUP BY Dept_id;

SELECT Student_id,
COUNT(*) AS 'Total Students'
FROM Student
GROUP BY City;

SELECT Dept_id,
COUNT(*)  
FROM Student
GROUP BY Dept_id
HAVING COUNT(*)> 2;

SELECT Course_id,
AVG(Marks)
FROM Enrollments
GROUP BY Course_id
HAVING AVG(Marks)>80;

#subquerries
SELECT * FROM Enrollments
WHERE marks = (
				SELECT Max(Marks)
                FROM Enrollments
			   );
               
		
SELECT *FROM Student
WHERE Dept_id=(
	SELECT Dept_id FROM Student
    WHERE Student_name='Amit');
    
    
SELECT * FROM Student
WHERE City = (
	SELECT City FROM Student
	WHERE Student_name='Amit');
    
Delimiter $$
CREATE PROCEDURE GetAllStudents()
BEGIN 
	select * from Student;
END$$

delimiter ;

Delimiter $$
CREATE PROCEDURE GetStudentsByDept(IN dep INT)
BEGIN
	SELECT * FROM Student
    WHERE Dept_id = dep;
END$$

Delimiter ;

#Execute
CALL GetStudentsByDept(3);