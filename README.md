# College Registration System

**Python · SQLite · Database Programming**

A college registration application developed as a final project for Chapter 14 (Database Programming). The application is designed to manage student records, course records, and course enrollments using a relational SQLite database and a menu-driven client interface.

> **Project status:** In development. This README describes the assignment requirements and intended functionality, not a claim that every feature is implemented or tested.

## Table of contents

- [Overview](#overview)
- [Features](#features)
- [Database design](#database-design)
- [Application architecture](#application-architecture)
  - [UML class diagram](#uml-class-diagram)
- [Project structure](#project-structure)
- [Getting started](#getting-started)
- [Application workflow](#application-workflow)
- [Database programming requirements](#database-programming-requirements)
- [Testing checklist](#testing-checklist)
- [Development roadmap](#development-roadmap)
- [Presentation and submission](#presentation-and-submission)
- [Project documentation](#project-documentation)

## Overview

The College Registration System provides a centralized way to store student and course information and associate students with the courses in which they enroll. Rather than relying exclusively on in-memory collections, the system persists records in a local SQLite database.

The project demonstrates relational database design, object-oriented programming, file deserialization, parameterized SQL, table joins, transaction management, and database exception handling in Python.

## Features

The following capabilities are planned or required by the project specification:

- Initialize a SQLite database and create missing tables automatically.
- Import student and course records from instructor-provided pickled data files.
- Update existing student and course records when their primary keys match imported records.
- Enroll a student in a course through the application menu.
- Validate student and course identifiers before accepting an enrollment.
- Prevent duplicate student/course enrollments.
- Retrieve a student's enrolled courses using a SQL join and filtering.
- Preserve database records between application sessions.
- Handle database failures gracefully and roll back unsuccessful transactions.
- Close the database connection when the application exits.

The exact menu options and demonstration sequence should follow the instructor's provided video. A Tkinter interface may be used as a presentation layer if it satisfies those requirements.

## Database design

The system uses three related tables: `Students`, `Courses`, and `Enrollments`.

| Table | Column | Purpose / constraint |
| --- | --- | --- |
| Students | StudentID | Primary key; unique student identifier |
| Students | Name | Student name |
| Students | Major | Academic major |
| Courses | CourseID | Primary key; unique course identifier |
| Courses | Title | Course title |
| Courses | Department | Academic department |
| Courses | Credits | Course credit value |
| Enrollments | EnrollmentID | Primary key; unique enrollment identifier |
| Enrollments | StudentID | Foreign key referencing Students.StudentID |
| Enrollments | CourseID | Foreign key referencing Courses.CourseID |
| Enrollments | EnrollDate | Date of enrollment |

### Entity-relationship diagram

```mermaid
erDiagram
    STUDENTS ||--o{ ENROLLMENTS : has
    COURSES ||--o{ ENROLLMENTS : contains
    STUDENTS {
        int StudentID PK
        string Name
        string Major
    }
    COURSES {
        int CourseID PK
        string Title
        string Department
        int Credits
    }
    ENROLLMENTS {
        int EnrollmentID PK
        int StudentID FK
        int CourseID FK
        string EnrollDate
    }
```

`Enrollments` is a junction table that resolves the many-to-many relationship between students and courses. A student can enroll in multiple courses, and a course can contain multiple students. Each enrollment must reference an existing student and course.

A recommended implementation is a composite `UNIQUE (StudentID, CourseID)` constraint to prevent duplicate enrollments at the database level. This is a proposed design detail; the assignment explicitly requires duplicate enrollment handling.

Foreign-key enforcement must be enabled on the database connection:

```python
cur.execute('PRAGMA foreign_keys = ON')
```

## Application architecture

The assignment describes model classes, a database-access class, a data loader, and a client program. The following is a conceptual responsibility diagram, not a reproduction of the instructor's exact class diagram.

```mermaid
flowchart TD
    User[User] --> Client[Client program / menu]
    UI[Optional Tkinter interface] <--> Client
    Client --> Loader[Data loader]
    Client --> Access[Database-access class]
    Loader --> Files[students.dat and courses.dat]
    Loader --> Access
    Access --> DB[(SQLite database)]
    Client --> Models[Student / Course / Enrollment models]
    Access --> Models
```

| Component | Responsibility |
| --- | --- |
| Student model | Represent student ID, name, and major. |
| Course model | Represent course ID, title, department, and credits. |
| Enrollment model | Represent the relationship between a student and course, including enrollment date. |
| Database-access class | Manage connections, table creation, SQL operations, commits, rollbacks, and database errors. |
| Data loader | Read the provided pickle files and coordinate importing their records. |
| Client program | Start the application, initiate data loading, coordinate menu operations, and shut down cleanly. |
| Optional GUI | Present controls and display results without embedding SQL in widget definitions. |

The instructor-provided Skeleton folder should be the starting point. Preserve its required class names, method signatures, and file organization. Keep generated PyUIBuilder layout code separate from handwritten event handlers and application logic so that future UI exports do not overwrite functional code.

### UML class diagram

The following class diagram reflects the Python classes currently inspected in the repository: `Student`, `Course`, `Enrollment`, `RegistrationDatabase`, and `DataLoader`. It documents their attributes, methods, and dependencies rather than the database table relationships shown in the entity-relationship diagram above.

```mermaid
classDiagram
    direction TB

    class Student {
        -__student_id
        -__name
        -__major
        +__init__(student_id, name, major)
        +get_student_id()
        +get_name()
        +get_major()
        +set_student_id(student_id)
        +set_name(name)
        +set_major(major)
        +__str__()
        +__repr__()
        +print_student()
    }

    class Course {
        -__course_id
        -__title
        -__department
        -__credits
        +__init__(course_id, title, department, credits)
        +get_course_id()
        +get_title()
        +get_department()
        +get_credits()
        +set_course_id(course_id)
        +set_title(title)
        +set_department(department)
        +set_credits(credits)
        +__str__()
        +__repr__()
        +print_course()
    }

    class Enrollment {
        -__student_id
        -__course_id
        -__enroll_date
        +__init__(student_id, course_id, enroll_date)
        +get_student_id()
        +get_course_id()
        +get_enroll_date()
        +set_student_id(student_id)
        +set_course_id(course_id)
        +set_enroll_date(enroll_date)
        +__str__()
        +__repr__()
        +print_enrollment()
    }

    class RegistrationDatabase {
        -__conn
        -__cur
        +__init__(db_name)
        -__create_tables()
        +add_student(student)
        +update_student(student)
        +student_exists(student_id) bool
        +get_all_students() List~Student~
        +add_course(course)
        +update_course(course)
        +course_exists(course_id) bool
        +get_all_courses() List~Course~
        +add_enrollment(enrollment)
        +get_all_enrollments() list
        +get_students_in_course(course_id) tuple
        +get_courses_for_student(student_id) tuple
        +commit()
        +rollback()
        +close()
    }

    class DataLoader {
        -__db
        +__init__(db)
        +load_students(file_path)
        +load_courses(file_path)
    }

    DataLoader --> RegistrationDatabase : holds database reference
    DataLoader ..> Student : imports for loading
    DataLoader ..> Course : imports for loading
    RegistrationDatabase ..> Student : accepts and constructs
    RegistrationDatabase ..> Course : accepts and constructs
    RegistrationDatabase ..> Enrollment : accepts
```

**Diagram notation:** `+` denotes a public operation and `-` denotes a private/name-mangled member. Solid arrows represent a stored reference; dashed arrows represent usage dependencies, not inheritance. Return types shown describe the existing method behavior rather than Python type annotations.

**Implementation notes:**

- `RegistrationDatabase` implements all 17 declared methods and encapsulates the SQLite connection and cursor.
- `Student` and `Course` encapsulate record attributes and expose getters and setters.
- `DataLoader` stores a database reference; its two loading methods are currently stubs. Each file load is intended to be committed as a single transaction.
- `Enrollment` is implemented in `enrollment.py`. It stores student and course identifiers and the enrollment date, exposes getters and setters, and supplies the values required by `add_enrollment()`. It associates records through identifiers rather than inheriting from `Student` or `Course`.
- The client and optional GUI are represented in the architecture flowchart above rather than as classes with unverified methods.

## Project structure

The specification requires classes under `project/` and provided data files under `project/data/`. The following is an illustrative target structure; adapt filenames to the actual starter code.

```text
Project/
├── README.md
├── project.docx
└── project/
    ├── client.py              # Application entry point (example name)
    ├── student.py             # Student model
    ├── course.py              # Course model
    ├── enrollment.py          # Enrollment model
    ├── database.py            # SQLite access
    ├── data_loader.py         # Pickle file loading
    ├── data/
    │   ├── students.dat
    │   └── courses.dat
    └── registration.db        # Example generated database filename
```

The submission must include the source files, provided data files, and either the SQLite database or the script that creates it.

## Getting started

### Prerequisites

- Python 3 with the standard-library `sqlite3` and `pickle` modules.
- Git (for cloning and version control).
- Instructor-provided starter code and data files.
- Optional: Visual Studio Code, Tkinter, and PyUIBuilder for interface development.

### Clone the repository

```bash
git clone https://github.com/DiRektEXE/Project.git
cd Project
```

Open the repository in Visual Studio Code if desired:

```bash
code .
```

### Prepare the data files

Place the instructor-provided files in `project/data/`:

| File | Deserialized format |
| --- | --- |
| `students.dat` | List of `(StudentID, Name, Major)` tuples |
| `courses.dat` | List of `(CourseID, Title, Department, Credits)` tuples |

Example records from the assignment:

```python
# students.dat
[(1, 'John Smith', 'Computer Science'),
 (2, 'Mary Thompson', 'Computer Science')]

# courses.dat
[(1, 'Introduction to Object-oriented Programming', 'Computer Science', 3),
 (2, 'Database Systems', 'Computer Science', 3)]
```

Only deserialize trusted pickle files, such as the instructor-provided files; unpickling arbitrary files can execute malicious code.

### Run the application

Once the client is implemented, run the actual entry point. For example, if the starter uses `project/client.py` and supports direct execution:

```bash
python project/client.py
```

This command is illustrative until the final entry-point filename and import layout are confirmed. The core standard-library modules do not require pip installation. Any additional GUI dependencies should be documented once chosen.

## Application workflow

1. Launch the client program.
2. Open the SQLite connection and enable foreign-key enforcement.
3. Create the required tables if they do not exist.
4. Load the student and course files using `pickle` and import their records into SQLite.
5. Update matching primary-key records rather than creating duplicates.
6. Present the application menu to the user.
7. When enrolling a student, validate both IDs, check or enforce uniqueness, and save the enrollment date.
8. Commit successful changes; roll back failed database operations and report the error.
9. Retrieve enrollment information through filtered queries and joins as needed.
10. Close the database connection when exiting.

Enrollment records originate from menu operations, not from the initial student and course data files.

## Database programming requirements

| Technique | Expected application |
| --- | --- |
| `sqlite3.connect()` | Open the connection at startup and close it at exit. |
| `CREATE TABLE IF NOT EXISTS` | Initialize all three tables without deleting existing records. |
| `PRIMARY KEY` / `FOREIGN KEY` | Identify rows and maintain valid enrollment relationships. |
| `PRAGMA foreign_keys = ON` | Enable referential integrity for the connection. |
| Parameterized `INSERT` / `UPDATE` | Bind variable values using `?` placeholders instead of string interpolation. |
| `SELECT ... WHERE` | Retrieve records matching user-supplied criteria using bound parameters. |
| SQL joins | Combine related table data, such as courses enrolled in by a student. |
| `commit()` / `rollback()` | Persist successful transactions or undo failed changes. |
| `sqlite3.Error` | Catch database failures and handle them appropriately. |
| `sqlite3.IntegrityError` | Handle duplicate enrollments and other constraint violations specifically. |

### Enrollment validation

The enrollment operation must reject invalid student IDs, invalid course IDs, and duplicate student/course combinations. No invalid enrollment should remain in the database after a failed transaction. Specific integrity exceptions should be handled before more general SQLite exceptions.

### Data import behavior

Importing the same data files again should not create duplicate primary-key rows. Existing records should be updated when matching IDs are encountered, while new IDs should be inserted. Existing enrollments must remain valid after imports.

## Testing checklist

These are proposed verification cases; they do not represent completed tests.

| Test case | Expected result |
| --- | --- |
| First application launch | All three tables are created. |
| Repeated application launch | Existing tables and records are preserved. |
| Import valid data files | Student and course records are stored. |
| Import the same records again | No duplicate primary-key records are created. |
| Import a changed record with an existing ID | Existing row is updated. |
| Enroll valid student in valid course | Enrollment is saved with its date. |
| Enroll with invalid student ID | Operation is rejected. |
| Enroll with invalid course ID | Operation is rejected. |
| Repeat an existing enrollment | Duplicate is rejected. |
| Query enrolled courses | Only the selected student's enrolled courses appear. |
| Query student with no enrollments | Empty result is handled appropriately. |
| Encounter a database error | Failed transaction is rolled back and error is handled. |
| Exit and reopen | Committed records persist. |

An external SQLite viewer may be used to inspect tables during testing, as permitted by the assignment.

## Development roadmap

- [ ] Review Chapter 14, the instructor video, and the provided starter code.
- [ ] Organize model classes and project files.
- [ ] Implement database connection lifecycle and schema creation.
- [ ] Enable foreign-key enforcement.
- [ ] Implement pickle loading and parameterized record imports.
- [ ] Implement enrollment creation and validation.
- [ ] Implement filtered queries and table joins.
- [ ] Implement the client menu and connect interface events to application logic.
- [ ] Implement exception handling and transaction rollback.
- [ ] Verify expected output and persistence.
- [ ] Record the presentation and submit the final project.

## Presentation and submission

The assignment requires one presentation video recorded and submitted through Panopto in Blackboard. It must include a functional demonstration following the instructor's example and a technical walkthrough covering:

1. Table creation and foreign-key enforcement.
2. Loading student and course files using parameterized INSERT/UPDATE statements.
3. A query joining tables, including how its conditions connect or filter records.
4. Enrollment logic, invalid IDs, and duplicate enrollment handling.
5. Database exception handling and transaction rollback.
6. The most challenging part of development and how it was resolved.

### Grading rubric

| Category | Points |
| --- | ---: |
| Source code and quality | 20 |
| Expected output accuracy | 10 |
| Presentation completion and quality | 20 |
| **Total** | **50** |

### Submission checklist

- [ ] GitHub repository contains all source code.
- [ ] Both instructor-provided data files are included.
- [ ] SQLite database file or database-creation script is included.
- [ ] Presentation video is recorded and submitted in Blackboard via Panopto.

## Project documentation

The original assignment specification is available in [project.docx](project.docx). It remains the authoritative reference for assignment requirements, diagrams, and grading. The instructor-provided video and Skeleton folder should be consulted for exact menu behavior and starter-code interfaces.

This project is intended for educational use and focuses on the database programming techniques covered in Chapter 14. No separate license is asserted in this README.
