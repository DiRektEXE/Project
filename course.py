class Course:
    def __init__(self, course_id, title, department, credits):
        self.__course_id = course_id
        self.__title = title
        self.__department = department
        self.__credits = credits

    # Getters for Couse Objects
    def get_course_id(self):
        return self.__course_id

    def get_title(self):
        return self.__title

    def get_department(self):
        return self.__department

    def get_credits(self):
        return self.__credits

    # Setters for Course Objects
    def set_course_id(self, course_id):
        self.__course_id = course_id

    def set_title(self, title):
        self.__title = title

    def set_department(self, department):
        self.__department = department

    def set_credits(self, credits):
        self.__credits = credits

    # String representation of Course Objects
    def __str__(self):
        return f"Course ID: {self.__course_id}, Course Title: {self.__title}, Department: {self.__department}, Credits: {self.__credits}"

    # Representation of Course Objects for debugging
    def __repr__(self):
        return f"Course({self.__course_id}, {self.__title!r}, {self.__department!r}, {self.__credits})"

    # Visually appealing formatted representation of Course Objects
    def print_course(self):
        print("Course Information")
        print("------------------------------------------")
        print(f"Course ID: {self.__course_id}")
        print(f"Course Title: {self.__title}")
        print(f"Department: {self.__department}")
        print(f"Credits: {self.__credits}")