import sqlite3
import datetime

from registration_database import RegistrationDatabase
from data_loader import DataLoader
from enrollment import Enrollment

DATABASE_NAME = 'registration.db'
STUDENTS_FILE = 'data/students.dat'
COURSES_FILE = 'data/courses.dat'


def main():
    # Create the RegistrationDatabase and DataLoader objects
    database = RegistrationDatabase(DATABASE_NAME)


    # Create a menu loop to allow the user various kinds of operation until exits.
    
    try:
        loader = DataLoader(database)
            
        # Load courses and students data from files to the tables
        load_students(loader, database)
        load_courses(loader, database)

        
        while True:
            display_menu()
            choice = read_int("Enter your choice (1-6, 0 to exit): ")
            if choice is None:
                print("Invalid input. Please enter a number between 0 and 6.")
                continue

            if choice == 0:
                print()
                print("Exiting the program.")
                break
            elif choice == 1:
                print()
                enroll_student(database)
            elif choice == 2:
                print()
                view_all_students(database)
            elif choice == 3:
                print()
                view_all_courses(database)
            elif choice == 4:
                print()
                view_all_enrollments(database)
            elif choice == 5:
                print()
                view_students_in_course(database)
            elif choice == 6:
                print()
                view_courses_for_student(database)
            else:
                print()
                print("Invalid choice. Please try again.")
    # perform cleanup
    finally:
        # Close database connection after exiting the loop
        database.close()
    


def display_menu():
    # Print the numbered menu of available actions.
    print()
    print("Registration System Menu:")
    print("-------------------------")
    print("1. Enroll Student")
    print("2. View All Students")
    print("3. View All Courses")
    print("4. View All Enrollments")
    print("5. View Students in a Course")
    print("6. View Courses for a Student")
    print("0. Exit\n")


def read_int(prompt):
    # A utility function shared by all worker function for interger reading and validation.
    # Prompt the user for input and return it as an int, or None if invalid.
    try:
        return int(input(prompt))
    except ValueError:
        return None


def load_students(loader, db):
    # Load STUDENTS_FILE through loader. Print how many records were added
    # and updated. Use try/except statement to catch various error and roll back transaction in error.
    try:
        inserted_count, updated_count = loader.load_students(STUDENTS_FILE)

        # Display the inserted and updated counts
        print(f"Students inserted: {inserted_count}")
        print(f"Students updated: {updated_count}")

    except Exception as e:
        # Rollback Transaction
        db.rollback()
        print(f"Error occurred while loading students: {e}")

def load_courses(loader, db):
    # Similar to load_students(loader, db)
    # Use try/except statement to catch various errors and roll back transaction in case of error
    try:
        # Call the loader to load the courses from COURSES_FILE and add them to the database.
        inserted_count, updated_count = loader.load_courses(COURSES_FILE)
        
        # Print how many records were added and updated.
        # Display the inserted and updated counts
        print(f"Courses inserted: {inserted_count}")
        print(f"Courses updated: {updated_count}")
    
    except Exception as e:
        # Rollback Transaction
        db.rollback()
        print(f"Error occurred while loading courses: {e}")
        

def enroll_student(db):
    # Show the current students and courses.
    print("Current Students:")
    view_all_students(db)
    print("\nCurrent Courses:")
    view_all_courses(db)

    # Read a StudentID and CourseID from the user and verify both exist.
    student_id = read_int("Enter StudentID to enroll: ")
    if student_id is None:
        print("Invalid StudentID. Please enter a valid integer.")
        return
    
    course_id = read_int("Enter CourseID to enroll in: ")
    if course_id is None:
        print("Invalid CourseID. Please enter a valid integer.")
        return

    if not db.student_exists(student_id):
        print(f"Student with ID {student_id} does not exist.")
        return
    if not db.course_exists(course_id):
        print(f"Course with ID {course_id} does not exist.")
        return

    # Add the enrollment and print status message of transaction.    
    enrollment = Enrollment(student_id, course_id, datetime.datetime.now())
    try:
        db.add_enrollment(enrollment)
        print(f"Student {student_id} enrolled in course {course_id} successfully.")

    except sqlite3.IntegrityError as e:
        db.rollback()
        print(f"Error occurred while enrolling student: {e}")

    except sqlite3.Error as e:
        db.rollback()
        print(f"An unexpected error occurred: {e}")


def view_all_students(db):
    # Print every student in the database.
    students = db.get_all_students()
    
    if not students:
        print("No students found in the database.")
    else:
        print("Students:")
        for student in students:
            print(student)  # Call the __str__ method to display student details


def view_all_courses(db):
    # Print every course in the database.
    courses = db.get_all_courses()
    
    if not courses:
        print("No courses found in the database.")
    else:
        print("Courses:")
        for course in courses:
            print(course)  # Call the __str__ method to display course details


def view_all_enrollments(db):
    # Print every enrollment as "Student: ...   Course: ...".
    enrollments = db.get_all_enrollments()

    if not enrollments:
        print("No enrollments found in the database.")
    else:
        print("Enrollments:")
        for student_name, course_title in enrollments:
            print(f"Student: {student_name}   Course: {course_title}")


def view_students_in_course(db):
    # Show the courses
    view_all_courses(db)

    # Read a CourseID from the user
    course_id = read_int("Enter CourseID to view students: ")
    if course_id is None:
        print("Invalid CourseID. Please enter a valid integer.")
        return

    # Print every student enrolled in that course.
    course_title, student_names = db.get_students_in_course(course_id)
    if course_title is None:
        print(f"Course with ID {course_id} does not exist.")
    elif not student_names:
        print(f"No students are enrolled in the course '{course_title}'.")
    else:
        print(f"Students enrolled in '{course_title}':")
        for name in student_names:
            print(name) 


def view_courses_for_student(db):
    # Show the students
    view_all_students(db)

    # Read a StudentID from the user
    student_id = read_int("Enter StudentID to view courses this student enrolled in: ")
    if student_id is None:
        print("Invalid StudentID. Please enter a valid integer.")
        return
    
    # Print every course that the student is enrolled in.
    student_name, course_titles = db.get_courses_for_student(student_id)
    if student_name is None:
        print(f"Student name is invalid.")
        return
    elif not course_titles:
        print(f"{student_name} is not enrolled in any courses.")
        return
    else:
        print(f"{student_name} is enrolled in the following courses:")
        for title in course_titles:
            print(title) 


# Execute the main function.
if __name__ == '__main__':
    main()
