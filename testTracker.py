import unittest
from unittest import TestCase


from taskValidator import *

class TestTaskValidator(TestCase):
    def setUp(self):
        self.validator = TaskValidator()
        '''Each test must be repeatable and independent of the order in which tests run.'''

    def test_empty_title_error(self):
        is_valid, error = self.validator.validate("", "TDD")

        self.assertFalse(is_valid)
        self.assertEqual(error, "Title is required.")

    def test_spaces_only_title_error(self):
        is_valid, error = self.validator.validate("", "TDD")

        self.assertFalse(is_valid)
        self.assertEqual(error, "Title is required.")

    def test_empty_subject_error(self):
        is_valid, error = self.validator.validate("Project", "")

        self.assertFalse(is_valid)
        self.assertEqual(error, "Subject is required.")

    def test_spaces_only_subject_error(self):
        is_valid, error = self.validator.validate("Project", " ")

        self.assertFalse(is_valid)
        self.assertEqual(error, "Subject is required.")

    '''No test for description cause it is optional.'''

    def test_title_boundary_50_chars_valid(self):
        title_50 = "a" * 50
        is_valid, error = self.validator.validate(title_50, "TDD")
        self.assertTrue(is_valid)


    def test_title_of_51_characters_is_invalid(self):
        title_51 = "a" * 51
        is_valid, error = self.validator.validate(title_51, "TDD")
        self.assertFalse(is_valid)
        self.assertEqual(error, "Title must be 50 characters or fewer.")

    def test_surrounding_whitespace_is_ignored(self):
        is_valid, error = self.validator.validate("  Project  ", "  TDD  ")
        self.assertTrue(is_valid)
        self.assertEqual(error["title"], "Project")
        self.assertEqual(error["subject"], "TDD")



if __name__ == "__main__":
    unittest.main()