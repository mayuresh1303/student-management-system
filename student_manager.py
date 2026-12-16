import sqlite3
from database import get_connection, initialize_database
from validators import validate_student


class StudentManager:
    def __init__(self):
        initialize_database()

    @staticmethod
    def _to_dict(row):
        return dict(row) if row else None

    def add_student(self, name, age, gender, course, email, phone):
        validate_student(name, age, gender, course, email, phone)
        try:
            with get_connection() as connection:
                connection.execute("""
                    INSERT INTO students (name, age, gender, course, email, phone)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (name.strip(), age, gender.strip(), course.strip(),
                      email.strip().lower(), phone.strip()))
        except sqlite3.IntegrityError as error:
            if "students.email" in str(error):
                raise ValueError("A student with this email already exists.") from error
            raise ValueError("Could not save the student record.") from error

    def get_all_students(self):
        with get_connection() as connection:
            rows = connection.execute(
                "SELECT * FROM students ORDER BY id"
            ).fetchall()
        return [dict(row) for row in rows]

    def get_student(self, student_id):
        with get_connection() as connection:
            row = connection.execute(
                "SELECT * FROM students WHERE id = ?", (student_id,)
            ).fetchone()
        return self._to_dict(row)

    def search_students(self, term):
        search_term = f"%{term.strip()}%"
        with get_connection() as connection:
            rows = connection.execute("""
                SELECT * FROM students
                WHERE CAST(id AS TEXT) LIKE ?
                   OR name LIKE ? COLLATE NOCASE
                   OR course LIKE ? COLLATE NOCASE
                ORDER BY id
            """, (search_term, search_term, search_term)).fetchall()
        return [dict(row) for row in rows]

    def update_student(self, student_id, name, age, gender, course, email, phone):
        validate_student(name, age, gender, course, email, phone)
        try:
            with get_connection() as connection:
                cursor = connection.execute("""
                    UPDATE students
                    SET name = ?, age = ?, gender = ?, course = ?, email = ?, phone = ?
                    WHERE id = ?
                """, (name.strip(), age, gender.strip(), course.strip(),
                      email.strip().lower(), phone.strip(), student_id))
                return cursor.rowcount > 0
        except sqlite3.IntegrityError as error:
            if "students.email" in str(error):
                raise ValueError("Another student already uses this email.") from error
            raise ValueError("Could not update the student record.") from error

    def delete_student(self, student_id):
        with get_connection() as connection:
            cursor = connection.execute(
                "DELETE FROM students WHERE id = ?", (student_id,)
            )
            return cursor.rowcount > 0

    def count_students(self):
        with get_connection() as connection:
            return connection.execute(
                "SELECT COUNT(*) FROM students"
            ).fetchone()[0]
