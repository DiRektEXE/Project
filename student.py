class Student:

    # Constructor for Student Objects
    def __init__(self, student_id, name, major):
        self.__student_id = student_id
        self.__name = name
        self.__major = major

    # Getters for Student Objects
    def get_student_id(self):   
        return self.__student_id

    def get_name(self):
        return self.__name

    def get_major(self):
        return self.__major

    # Setters for Student Objects
    def set_student_id(self, student_id):
        self.__student_id = student_id

    def set_name(self, name):
        self.__name = name

    def set_major(self, major):
        self.__major = major

    # String representation of Student Objects
    def __str__(self):
        return f"StudentID: {self.__student_id}, Name: {self.__name}, Major: {self.__major}"

    # Representation of Student Objects for debugging
    def __repr__(self):
        return f"Student({self.__student_id}, {self.__name}, {self.__major})"

    # Visually appealing formatted representation of Student Objects
    def print_student(self):
        print("Student Information")
        print("--------------------")
        print(f"StudentID: {self.__student_id}")
        print(f"Name: {self.__name}")
        print(f"Major: {self.__major}")