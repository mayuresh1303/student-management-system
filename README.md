# Student Management System (Python + SQLite)

A beginner-friendly, menu-driven Student Management System built with Python and SQLite. It supports CRUD operations (Create, Read, Update, Delete), searching, input validation, and automated unit tests.

## Features

- Add a student record
- View all student records
- Search by student ID, name, or course
- Update student details
- Delete a student record with confirmation
- Display total student count
- Validate age, email, phone number, and required fields
- Prevent duplicate email addresses
- Store records locally in SQLite (`students.db`)
- Run automated unit tests

## Technology

- Python 3.9+
- SQLite (included with Python)
- `unittest` for tests

No third-party packages are required.

## Project structure

```text
student_management_system/
├── main.py
├── student_manager.py
├── database.py
├── validators.py
├── tests/
│   └── test_student_manager.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup and run (Windows)

1. Install Python 3.9 or newer.
2. Open Command Prompt or the VS Code terminal.
3. Move into this project folder:

   ```bash
   cd student_management_system
   ```

4. Run the application:

   ```bash
   python main.py
   ```

The database file is created automatically the first time the application runs.

## Run tests

From the project root:

```bash
python -m unittest discover -s tests -v
```

## Push to GitHub

1. Create a new empty repository on GitHub, for example `student-management-system`.
2. Open a terminal in this project folder.
3. Run these commands (replace the URL with your own repository URL):

   ```bash
   git init
   git add .
   git commit -m "Initial commit: Student Management System"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/student-management-system.git
   git push -u origin main
   ```

If Git asks you to sign in, complete the GitHub authentication in your browser.

## Notes

- Do not upload `students.db`; it is ignored by Git.
- Use sample/fake student data while testing.
- This is a learning project, not a production student information system.
