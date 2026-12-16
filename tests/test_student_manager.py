import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import database
from student_manager import StudentManager


class StudentManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test_students.db"
        self.database_patcher = patch.object(database, "DATABASE_PATH", self.db_path)
        self.database_patcher.start()
        self.manager = StudentManager()

    def tearDown(self):
        self.database_patcher.stop()
        self.temp_dir.cleanup()

    def test_add_and_get_student(self):
        self.manager.add_student("Asha Patil", 20, "Female", "BCA",
                                 "asha@example.com", "9876543210")
        student = self.manager.get_student(1)
        self.assertEqual(student["name"], "Asha Patil")

    def test_duplicate_email_is_rejected(self):
        data = ("Asha Patil", 20, "Female", "BCA", "asha@example.com", "9876543210")
        self.manager.add_student(*data)
        with self.assertRaises(ValueError):
            self.manager.add_student("Ravi Shah", 21, "Male", "BSc",
                                     "asha@example.com", "9876543211")

    def test_update_student(self):
        self.manager.add_student("Asha Patil", 20, "Female", "BCA",
                                 "asha@example.com", "9876543210")
        self.manager.update_student(1, "Asha P", 21, "Female", "MCA",
                                    "asha@example.com", "9876543210")
        self.assertEqual(self.manager.get_student(1)["course"], "MCA")

    def test_delete_student(self):
        self.manager.add_student("Asha Patil", 20, "Female", "BCA",
                                 "asha@example.com", "9876543210")
        self.assertTrue(self.manager.delete_student(1))
        self.assertIsNone(self.manager.get_student(1))

    def test_invalid_age_is_rejected(self):
        with self.assertRaises(ValueError):
            self.manager.add_student("Asha", 2, "Female", "BCA",
                                     "asha@example.com", "9876543210")


if __name__ == "__main__":
    unittest.main()
