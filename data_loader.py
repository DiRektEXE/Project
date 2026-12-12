from student import Student
from course import Course
import pickle


class DataLoader:
    """Reads student and course data from pickled .dat files and loads data into
    the database. Existing rows should be updated and new rows inserted.
    Each file load is committed as a single transaction.
    """

    def __init__(self, db):
        self.__db = db

    def load_students(self, file_path):
        
        # Unpickle the list of (StudentID, Name, Major) tuples from file_path.
        with open(file_path, "rb") as file:
        # "rb"= read binary mode, since the file is a binary file
            data = pickle.load(file)

        # Initialize counters for inserted and updated records
        # record_count = len(data)
        inserted_count = 0
        updated_count = 0

        try:
            # Iterate through the deserialized records
            for student_id, name, major in data:
                # Construct a Student object
                student = Student(student_id, name, major)
            
                # Update the student in the database
                if self.__db.student_exists(student_id):
                    self.__db.update_student(student)
                    updated_count += 1
                else:
                    self.__db.add_student(student)
                    inserted_count += 1            

            # Commit once when file is successfully loaded.
            self.__db.commit()
        
        except Exception:
            # Rollback if any error occurs during the loading process
            self.__db.rollback()
            raise
        
        # Return (inserted_count, updated_count).
        return (inserted_count, updated_count)

    def load_courses(self, file_path):
        # Unpickle the list of (CourseID, Title, Department, Credits) tuples from file_path. 
        with open(file_path, "rb") as file:
            data = pickle.load(file)

        # Initialize counters for inserted and updated records
        inserted_count = 0
        updated_count = 0

        try:
            # Iterate through the unpickled records
            for course_id, title, department, credits in data:
                # Construct a Course object using the unpickled data
                course = Course(course_id, title, department, credits)

                # Update the course in the database
                if self.__db.course_exists(course_id):
                    self.__db.update_course(course)
                    upadted_cout += 1
                else:
                    self.__db.add_course(course)
                    inserted_count += 1 
            
            # Commit once after the entire file has been processed. 
            self.__db.commit()
        
        except Exception:
            # Rollback if any error occurs during the loading process
            self._db.rollback()
            raise
        
        # Return (inserted_count, updated_count).
        return(inserted_count, updated_count)
        
