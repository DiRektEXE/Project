# Testing Student and Course Class model implementations
# If an assertion evaluates to False, Python will raise an AssertionError. Otherwise, you'll see the success message.
from student import Student
from course import Course

# Test the get and set methods for all attributes of Student and Course classes

student = Student(1, "John Smith", "Computer Science")
course = Course(2, "Database Systems", "Computer Science", 3)

# Test getters
assert student.get_student_id() == 1
assert student.get_name() == "John Smith"
assert student.get_major() == "Computer Science"

assert course.get_course_id() == 2
assert course.get_title() == "Database Systems"
assert course.get_department() == "Computer Science"
assert course.get_credits() == 3

# Test setters
student.set_major("Mathematics")
assert student.get_major() == "Mathematics"

course.set_credits(4)
assert course.get_credits() == 4




print("All model tests passed!")
