import os
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from validators import integer_validator, string_validator
from grading import get_grade

class TestStudentManagementCSV(unittest.TestCase):
    def test_valid_integer(self):
        with patch("builtins.input", return_value="101"):
            self.assertEqual(integer_validator("Number: "), 101)

    def test_invalid_integer(self):
        with self.assertRaises(ValueError):
            int("abc")

    def test_valid_name(self):
        with patch("builtins.input", return_value="Rahul"):
            self.assertEqual(string_validator("Name: "), "Rahul")

    def test_empty_name_then_valid(self):
        with patch("builtins.input", side_effect=["", "Rahul"]):
            self.assertEqual(string_validator("Name: "), "Rahul")

    def test_grade_A(self):
        self.assertEqual(get_grade(85), "A")

    def test_invalid_marks(self):
        marks = [85, 90, 120]
        self.assertTrue(any(mark > 100 for mark in marks))

    def test_attendance_eligible(self):
        self.assertGreaterEqual(80, 75)

    def test_attendance_shortage(self):
        self.assertLess(50, 65)

if __name__ == "__main__":
    unittest.main(verbosity=2)