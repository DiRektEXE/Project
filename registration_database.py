# Database Access Layer for the College Registration System
import sqlite3

from student import Student
from course import Course
 

class RegistrationDatabase:
    """Handles all SQLite operations for the College Registration System."""

    def __init__(self, db_name='registration.db'):
        # Establish a connection to the SQLite database.
        self.__conn = sqlite3.connect(db_name)

        # Enable referential integrity to prevent enrollments
        # referencing nonexistent students or courses.
        self.__conn.execute('PRAGMA foreign_keys = ON')

        # Create a reusable cursor for executing SQL statements.
        self.__cur = self.__conn.cursor()

        # Initialize the required tables if they do not exist.
        self.__create_tables()


    def __create_tables(self):

        # Create the Students table, using StudentID as the
        # unique identifier for each student.
        
        cur = self.__cur
        cur.execute('''CREATE TABLE IF NOT EXISTS Students (
        StudentID INTEGER PRIMARY KEY NOT NULL, 
        Name TEXT NOT NULL, 
        Major TEXT NOT NULL)''')

        # Create the Courses table, using CourseID as the unique identifier for each course.
        cur.execute('''CREATE TABLE IF NOT EXISTS Courses (
        CourseID INTEGER PRIMARY KEY NOT NULL, 
        Title TEXT NOT NULL, 
        Department TEXT NOT NULL, 
        Credits INTEGER NOT NULL)''')
        
        # Create the Enrollments table to establish a many-to-many
        # relationship between students and courses.

        # Foreign keys ensure that referenced students and courses exist.
        # The composite UNIQUE constraint prevents a student from
        # enrolling in the same course more than once.
        cur.execute('''CREATE TABLE IF NOT EXISTS Enrollments (
        EnrollmentID INTEGER PRIMARY KEY NOT NULL, 
        StudentID INTEGER NOT NULL, 
        CourseID INTEGER NOT NULL, 
        EnrollDate TEXT NOT NULL,
        FOREIGN KEY (StudentID) REFERENCES Students(StudentID),
        FOREIGN KEY (CourseID) REFERENCES Courses(CourseID),
        CONSTRAINT UQ_StudentCourseID UNIQUE (StudentID, CourseID)
        )''')
              


    # ---------------- Students ----------------
    # Leave the transaction uncommitted so the DataLoader
    # can process an entire file as a single transaction.
    def add_student(self, student):
        # Insert a new row into the Students table using the given Student object.
        sql = """INSERT INTO Students (StudentID, Name, Major) VALUES (?, ?, ?)"""
        self.__cur.execute(sql, (student.get_student_id(), student.get_name(), student.get_major()))
        

    def update_student(self, student):
        # Update the Name and Major columns of the row whose StudentID matches
        # the given Student object.
        sql = """UPDATE Students SET Name = ?, Major = ? WHERE StudentID = ?"""
        self.__cur.execute(sql, (student.get_name(), student.get_major(), student.get_student_id()))
        

    def student_exists(self, student_id):
        # Return True if a row with this StudentID exists in Students, False otherwise.
        sql = """SELECT 1 FROM Students WHERE StudentID = ?"""
        self.__cur.execute(sql, (student_id,))
        return self.__cur.fetchone() is not None
        

    def get_all_students(self):
        # Return a list of Student objects, one per row in Students, ordered by StudentID.
        sql = """SELECT StudentID, Name, Major FROM Students ORDER BY StudentID"""
        self.__cur.execute(sql)
        rows = self.__cur.fetchall()
        return [Student(row[0], row[1], row[2]) for row in rows]
        

    # ---------------- Courses ----------------
    # Leave the transaction uncommitted so the DataLoader
    # can process an entire file as a single transaction.
    def add_course(self, course):
        # Insert a new row into the Courses table using the given Course object.
        sql = """INSERT INTO Courses (CourseID, Title, Department, Credits) VALUES (?, ?, ?, ?)"""
        self.__cur.execute(sql, (course.get_course_id(), course.get_title(), course.get_department(), course.get_credits()))
        

    def update_course(self, course):
        # Update the Title, Department, and Credits columns of the row whose
        # CourseID matches the given Course object.
        sql = """UPDATE Courses SET Title = ?, Department = ?, Credits = ? WHERE CourseID = ?"""
        self.__cur.execute(sql, (course.get_title(), course.get_department(), course.get_credits(), course.get_course_id()))
        

    def course_exists(self, course_id):
        # Return True if a row with this CourseID exists in Courses, False otherwise.
        sql = """SELECT 1 FROM Courses WHERE CourseID = ?"""
        self.__cur.execute(sql, (course_id,))
        return self.__cur.fetchone() is not None
        

    def get_all_courses(self):
        # Return a list of Course objects, one per row in Courses, ordered by CourseID.
        sql = """SELECT CourseID, Title, Department, Credits FROM Courses ORDER BY CourseID"""
        self.__cur.execute(sql)
        rows = self.__cur.fetchall()
        return [Course(row[0], row[1], row[2], row[3]) for row in rows]
    

    # ---------------- Enrollments ----------------

    def add_enrollment(self, enrollment):
        # Commit immediately because enrollments are processed
        # individually rather than through batch file imports.
        # Insert a new row into the Enrollments table using the given Enrollment object.
        sql = """INSERT INTO Enrollments (StudentID, CourseID, EnrollDate) VALUES (?, ?, ?)"""
        self.__cur.execute(sql, (enrollment.get_student_id(), enrollment.get_course_id(), enrollment.get_enroll_date()))
        self.__conn.commit()


    def get_all_enrollments(self):
        # Return a list of (student name, course title) tuples, one per row in
        # Enrollments, joined with Students and Courses.
        sql = """SELECT s.Name, c.Title
                 FROM Enrollments e
                 JOIN Students s ON e.StudentID = s.StudentID
                 JOIN Courses c ON e.CourseID = c.CourseID
                 ORDER BY s.Name, c.Title"""
        self.__cur.execute(sql)
        return self.__cur.fetchall() 


    def get_students_in_course(self, course_id):
        # Return a (course title, list of student names) tuple for the given
        # CourseID. The title should be None if the course does not exist.
        course_title_sql = """SELECT c.Title FROM Courses c WHERE CourseID = ?"""
        self.__cur.execute(course_title_sql, (course_id,))
        row = self.__cur.fetchone()

        # Guard clause: Exit early if no matching course exists.
        if row is None:
            # print("Can't Acquire Course\nReason: Course doesn't exist.")
            return (None,[])

        course_title = row[0]

        # Second query starts here
        student_names_sql = """
                SELECT s.Name
                FROM Enrollments e
                JOIN Students s ON e.StudentID = s.StudentID
                WHERE e.CourseID = ?
                ORDER BY s.Name 
                """
        self.__cur.execute(student_names_sql, (course_id,))
        rows = self.__cur.fetchall()
        student_names = [row[0] for row in rows]
        return (course_title, student_names)


    def get_courses_for_student(self, student_id):
        """
        Retrieve a student's name and enrolled course titles.

        Args:
            student_id: Unique identifier of the student.

        Returns:
            A tuple containing the student's name and an
            alphabetically ordered list of course titles.

            Returns (None, []) if the student does not exist.
            Returns (student_name, []) if the student exists
            but has no enrollments.
        """

        # Query 1: Retrieve the student's name and verify its existence
        student_name_sql = """SELECT s.Name FROM Students s WHERE StudentID = ? """
        self.__cur.execute(student_name_sql, (student_id,))
        row = self.__cur.fetchone()

        # Guard clause: Exit early if no matching student exists.
        if row is None:
            # print("Can't Acquire Student\nReason: Student doesn't exist.")
            return (None,[])

        # Extract the name from the single-column result tuple.
        student_name = row[0]

        # Query 2: Retrieve the titles of courses the student is enrolled in, ordered alphabetically
        course_titles_sql = """
                    SELECT c.Title
                    FROM Enrollments e
                    JOIN Courses c ON e.CourseID = c.CourseID
                    WHERE e.StudentID = ?
                    ORDER BY c.Title
                    """
        self.__cur.execute(course_titles_sql, (student_id,))

        # Retrieve all matching courses because a student may have multiple enrollments.
        rows = self.__cur.fetchall()

        # Convert single-element tuples into a list of strings.
        course_titles = [row[0] for row in rows]

        # Return both values in the expected tuple structure.
        return (student_name, course_titles)


    # ---------------- Transaction control ----------------

    def commit(self):
        # Commit any pending changes to the database.
        connection = self.__conn
        connection.commit()

    def rollback(self):
        # Roll back any pending, uncommitted changes to the database.
        connection = self.__conn
        connection.rollback()

    def close(self):
        # Close the database connection.
        connection = self.__conn
        connection.close()
