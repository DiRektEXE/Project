from student import Student
from course import Course
import pickle
import sqlite3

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
        record_count = len(data)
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
        
        except Exception as e:
            # Rollback if any error occurs during the loading process
            self.__db.rollback()
            raise e
        
        # Return (inserted_count, updated_count).
        return (inserted_count, updated_count)

    def load_courses(self, file_path):
        # Unpickle the list of (CourseID, Title, Department, Credits) tuples
        # from file_path. Commit once after the entire file has been processed. 
        # Return(inserted_count, updated_count).
        pass
