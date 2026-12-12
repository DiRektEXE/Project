import pickle

from student import Student
from course import Course


class DataLoader:
    """
    Imports student and course records from pickled data files.

    Inserts new records and updates existing records based on
    their primary keys.

    Each file import is treated as a single atomic transaction.
    If record processing fails, all pending changes from the
    transaction are rolled back.
    """

    def __init__(self, db):
        self.__db = db

    def load_students(self, file_path):
        """
    Import student records from a pickled data file.

    Args:
        file_path: Path to the student data file.

    Returns:
        A tuple containing the number of inserted and
        updated student records.

    Raises:
        Exception: If the file cannot be read or the
            import cannot be completed successfully.
    """
        
        # Unpickle the list of (StudentID, Name, Major) tuples from file_path.
        with open(file_path, "rb") as file:
            # "rb"= read binary mode, since the file is a binary file
            data = pickle.load(file)

        # Initialize counters for inserted and updated records
        inserted_count = 0
        updated_count = 0

        try:
            # Iterate through the deserialized records
            for student_id, name, major in data:
                # Convert the deserialized record into a Student model.
                student = Student(student_id, name, major)
            
                # Update existing records rather than duplicating primary keys.
                if self.__db.student_exists(student_id):
                    self.__db.update_student(student)
                    updated_count += 1
                else:
                    self.__db.add_student(student)
                    inserted_count += 1            

            # Commit only after all records have been processed successfully.
            self.__db.commit()
        
        except Exception:
            # Undo pending changes to prevent a partial file import.
            self.__db.rollback()
            raise
        
        return (inserted_count, updated_count)

    def load_courses(self, file_path):
        """ 
            Import course records from a pickled data file.
        
            Args:
                file_path: Path to the course data file.
                
            Returns:
                A tuple containing the number of inserted and updated course records.

            Raises:
                Exception: If the file cannot be read or the import cannot be completed successfully.       
        
        """
        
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
                    updated_count += 1
                else:
                    self.__db.add_course(course)
                    inserted_count += 1 
            
            # Commit only after all records have been processed successfully.
            self.__db.commit()
        
        except Exception:
            # Undo pending changes to prevent a partial file import.
            self.__db.rollback()
            raise

        return (inserted_count, updated_count)
        
