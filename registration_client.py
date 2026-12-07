import sqlite3
import pickle
import datetime

from registration_database import RegistrationDatabase
from data_loader import DataLoader
from enrollment import Enrollment

DATABASE_NAME = 'registration.db'
STUDENTS_FILE = 'data/students.dat'
COURSES_FILE = 'data/courses.dat'


def main():
    # Create the RegistrationDatabase and DataLoader objects
    # Load courses and students data from files to the tables
    # Create a menu loop to allow the user various kinds of operation until exits.
    pass


def display_menu():
    # Print the numbered menu of available actions.
    pass


def read_int(prompt):
    # A utility function shared by all worker function for interger reading and validation.
    # Prompt the user for input and return it as an int, or None if invalid.
    pass


def load_students(loader, db):
    # Load STUDENTS_FILE through loader. Print how many records were added
    # and updated. Use try/except statement to catch various error and roll back transaction in error.
    pass


def load_courses(loader, db):
    # Similar to load_students(loader, db)
    pass


def enroll_student(db):
    # Show the current students and courses.
    # Read a StudentID and CourseID from the user and verify both exist.
    # Add the enrollment and print status message of transaction.
    pass


def view_all_students(db):
    # Print every student in the database.
    pass


def view_all_courses(db):
    # Print every course in the database.
    pass


def view_all_enrollments(db):
    # Print every enrollment as "Student: ...   Course: ...".
    pass


def view_students_in_course(db):
    # Show the courses
    # Read a CourseID from the user
    # Print every student enrolled in that course.
    pass


def view_courses_for_student(db):
    # Show the students
    # Read a StudentID from the user
    # Print every course that the student is enrolled in.
    pass


# Execute the main function.
if __name__ == '__main__':
    main()
