# Enrollment Class inherits from Student and Course classes to represent a student's enrollment in a course.'
from student import Student
from course import Course

class Enrollment:
    def __init__(self, student_id, course_id, enroll_date):
        self.__student_id = student_id
        self.__course_id = course_id
        self.__enroll_date = enroll_date

    def set_student_id(self, student_id):
        self.__student_id = student_id

    def set_course_id(self, course_id):
        self.__course_id = course_id

    def set_enroll_date(self, enroll_date):
        self.__enroll_date = enroll_date    

    def get_student_id(self):
        return self.__student_id

    def get_course_id(self):
        return self.__course_id

    def get_enroll_date(self):
        return self.__enroll_date

    def __str__(self):
        return f"Enrollment(StudentID: {self.__student_id}, CourseID: {self.__course_id}, EnrollDate: {self.__enroll_date})"

    def __repr__(self):
        return f"Enrollment({self.__student_id}, {self.__course_id}, {self.__enroll_date})"

    def print_enrollment(self):
        print("Enrollment Information")
        print("----------------------")
        print(f"StudentID: {self.__student_id}")
        print(f"CourseID: {self.__course_id}")
        print(f"EnrollDate: {self.__enroll_date}")

    
    