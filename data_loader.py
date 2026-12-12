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
            commit = self.__db.session.commit()


        # Commit once when file is successfully loaded.
        # Return (inserted_count, updated_count).
        

    def load_courses(self, file_path):
        # Unpickle the list of (CourseID, Title, Department, Credits) tuples
        # from file_path. Commit once after the entire file has been processed. 
        # Return(inserted_count, updated_count).
        pass
