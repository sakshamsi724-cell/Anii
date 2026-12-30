# Remember these SQL commands
# Command	Meaning
# CREATE	Create a new table
# ALTER	Change table structure
# DROP	Delete a table
# TRUNCATE	Delete all rows
# INSERT	Add new records
# UPDATE	Modify existing records
# DELETE	Delete records
# SELECT	Retrieve records

# Easy trick to remember:
# - CREATE = Make something new.
# - ALTER = Change something existing.
# - DROP = Remove something completely

# SQL command categories
# Category	Full form	Purpose
# DDL	Data Definition Language	Structure changes
# DML	Data Manipulation Language	Data changes
# DQL	Data Query Language	Retrieve data
# DCL	Data Control Language	Permissions
# TCL	Transaction Control Language	Transactions

# Important commands to remember:
# - DDL: CREATE, ALTER, DROP, TRUNCATE
# - DML: INSERT, UPDATE, DELETE
# - DQL: SELECT
# - DCL: GRANT, REVOKE
# - TCL: COMMIT, ROLLBACK, SAVEPOINT

# SQL Commands List
# 1. Database commands
# CREATE DATABASE College;
# SHOW DATABASES;
# USE College;
# DROP DATABASE College;

# 2. Table commands
# CREATE TABLE Students (ID INT, Name VARCHAR(50), Age INT);
# SHOW TABLES;
# DESC Students;
# DROP TABLE Students;
# TRUNCATE TABLE Students;

# 3. ALTER TABLE commands
# ALTER TABLE Students ADD Email VARCHAR(100);
# ALTER TABLE Students DROP COLUMN Email;
# ALTER TABLE Students MODIFY Age BIGINT;
# ALTER TABLE Students RENAME COLUMN Name TO FullName;
# ALTER TABLE Students RENAME TO StudentDetails;

# 4. INSERT commands
# INSERT INTO Students (ID, Name, Age) VALUES (1, 'Rahul', 21);
# INSERT INTO Students (ID, Name, Age) VALUES (2, 'Amit', 22);
# INSERT INTO Students VALUES (3, 'Ravi', 23);

# 5. SELECT commands
# SELECT * FROM Students;
# SELECT Name FROM Students;
# SELECT DISTINCT Age FROM Students;
# SELECT * FROM Students WHERE Age = 21;
# SELECT * FROM Students WHERE Age > 20;
# SELECT * FROM Students ORDER BY Age ASC;
# SELECT * FROM Students ORDER BY Age DESC;
# SELECT * FROM Students LIMIT 5;

# 6. UPDATE commands
# UPDATE Students SET Age = 25 WHERE ID = 1;
# UPDATE Students SET Name = 'Dev' WHERE ID = 2;
# UPDATE Students SET Age = 23, Name = 'Aman' WHERE ID = 3;

# 7. DELETE commands
# DELETE FROM Students WHERE ID = 1;
# DELETE FROM Students WHERE Age < 18;
# DELETE FROM Students;

# 8. WHERE operators
# SELECT * FROM Students WHERE Age = 20;
# SELECT * FROM Students WHERE Age != 20;
# SELECT * FROM Students WHERE Age > 20;
# SELECT * FROM Students WHERE Age < 25;
# SELECT * FROM Students WHERE Age >= 20;
# SELECT * FROM Students WHERE Age <= 25;
# SELECT * FROM Students WHERE Age BETWEEN 18 AND 25;
# SELECT * FROM Students WHERE Name IN ('Rahul', 'Amit');
# SELECT * FROM Students WHERE Name LIKE 'A%';
# SELECT * FROM Students WHERE Name LIKE '%a';
# SELECT * FROM Students WHERE Age IS NULL;
# SELECT * FROM Students WHERE Age IS NOT NULL;

# 9. AND, OR, NOT
# SELECT * FROM Students WHERE Age > 18 AND Age < 25;
# SELECT * FROM Students WHERE Name = 'Rahul' OR Age = 22;
# SELECT * FROM Students WHERE NOT Age = 20;

# 10. Aggregate functions
# SELECT COUNT(*) FROM Students;
# SELECT SUM(Age) FROM Students;
# SELECT AVG(Age) FROM Students;
# SELECT MAX(Age) FROM Students;
# SELECT MIN(Age) FROM Students;

# 11. GROUP BY and HAVING
# SELECT Age, COUNT(*) FROM Students GROUP BY Age;
# SELECT Age, AVG(Age) FROM Students GROUP BY Age;
# SELECT Age, COUNT(*) FROM Students GROUP BY Age HAVING COUNT(*) > 1;

# 12. Joins
# SELECT * FROM Students INNER JOIN Marks ON Students.ID = Marks.ID;
# SELECT * FROM Students LEFT JOIN Marks ON Students.ID = Marks.ID;
# SELECT * FROM Students RIGHT JOIN Marks ON Students.ID = Marks.ID;
# SELECT * FROM Students CROSS JOIN Marks;

# 13. Constraints
# CREATE TABLE Employees (
# ID INT PRIMARY KEY, 
# Name VARCHAR(50) NOT NULL, 
# Email VARCHAR(100) UNIQUE, 
# Age INT CHECK (Age >= 18), 
# City VARCHAR(50) DEFAULT 'Agra');

# 14. Other useful commands
# SELECT * FROM Students ORDER BY Name ASC;
# SELECT * FROM Students ORDER BY Name DESC;
# SELECT Name AS StudentName FROM Students;
# SELECT * FROM Students WHERE Name LIKE '%Rah%';
# SELECT * FROM Students LIMIT 10;

# !below all these code use for user databases

#  Create database
# CREATE DATABASE student_db;

# -- Create user
# CREATE USER 'saii'@'localhost' IDENTIFIED BY 'Saii@123';

# -- Give all permissions
# GRANT ALL PRIVILEGES ON student_db.* TO 'saii'@'localhost';

# -- Check permissions
# SHOW GRANTS FOR 'saii'@'localhost';

# -- Remove INSERT permission
# REVOKE INSERT ON student_db.* FROM 'saii'@'localhost';

# -- Give SELECT and UPDATE permissions
# GRANT SELECT, UPDATE ON student_db.* TO 'saii'@'localhost';

# -- Remove all database permissions
# REVOKE ALL PRIVILEGES ON student_db.* FROM 'saii'@'localhost';

# -- Delete user--
# DROP USER 'saii'@'localhost';

# -- All tables in database
# GRANT SELECT ON Office.* TO 'saii'@'localhost';

# -- Only one table
# GRANT SELECT ON Office.employees TO 'saii'@'localhost';

# -- All databases and tables
# GRANT SELECT ON *.* TO 'saii'@'localhost';

# numbers = [10, 25, 45, 30, 15]

# first = second = float('-inf')

# for num in numbers:
#     if num > first:
#         second = first
#         first = num
#     elif num > second and num != first:
#         second = num

# print("Second highest:", second)


















































































































































































































































































































































































# # Important python term
# #  flush=True is useful for:
# # - Loading animations
# # - Progress bars
# # - Live output
# # - Real-time logs
# # - Displaying output during long-running programs