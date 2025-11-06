# File name: assignment09_tools_test.py
# Name: Delonte Roberts
# Date: 11-05-2025
# Class: CS3560

import unittest
from assignment09_tools import (
    is_even,
    word_count,
    reverse_string,
    fahrenheit_to_celsius,
    celsius_to_fahrenheit,
    average,
    capitalize_words,
    grade_letter,
    is_palindrome,
    safe_divide,
)

class TestAssignment09Tools(unittest.TestCase):

    # 1️⃣
    def test_is_even(self):
        self.assertTrue(is_even(4))
        self.assertFalse(is_even(7))
        with self.assertRaises(TypeError):
            is_even("two")

    # 2️⃣
    def test_word_count(self):
        self.assertEqual(word_count("Hello world"), 2)
        self.assertEqual(word_count("   spaced out   "), 2)
        with self.assertRaises(TypeError):
            word_count(1234)

    # 3️⃣
    def test_reverse_string(self):
        self.assertEqual(reverse_string("abc"), "cba")
        self.assertEqual(reverse_string("racecar"), "racecar")
        with self.assertRaises(TypeError):
            reverse_string(123)

    # 4️⃣
    def test_fahrenheit_to_celsius(self):
        self.assertEqual(fahrenheit_to_celsius(32), 0)
        self.assertEqual(fahrenheit_to_celsius(212), 100)
        with self.assertRaises(TypeError):
            fahrenheit_to_celsius("hot")

    # 5️⃣
    def test_celsius_to_fahrenheit(self):
        self.assertEqual(celsius_to_fahrenheit(0), 32)
        self.assertEqual(celsius_to_fahrenheit(100), 212)
        with self.assertRaises(TypeError):
            celsius_to_fahrenheit("cold")

    # 6️⃣
    def test_average(self):
        self.assertAlmostEqual(average([1, 2, 3, 4]), 2.5)
        self.assertEqual(average([10]), 10)
        with self.assertRaises(ValueError):
            average([])
        with self.assertRaises(TypeError):
            average([1, "a"])

    # 7️⃣
    def test_capitalize_words(self):
        self.assertEqual(capitalize_words("hello world"), "Hello World")
        self.assertEqual(capitalize_words("tHiS iS a TeSt"), "This Is A Test")
        with self.assertRaises(TypeError):
            capitalize_words(123)

    # 8️⃣
    def test_grade_letter(self):
        self.assertEqual(grade_letter(95), "A")
        self.assertEqual(grade_letter(75), "C")
        with self.assertRaises(ValueError):
            grade_letter(120)
        with self.assertRaises(TypeError):
            grade_letter("ninety")

    # 9️⃣
    def test_is_palindrome(self):
        self.assertTrue(is_palindrome("racecar"))
        self.assertTrue(is_palindrome("A man a plan a canal Panama"))
        self.assertFalse(is_palindrome("hello"))
        with self.assertRaises(TypeError):
            is_palindrome(123)

    # 🔟
    def test_safe_divide(self):
        self.assertAlmostEqual(safe_divide(10, 2), 5)
        self.assertAlmostEqual(safe_divide(-9, 3), -3)
        with self.assertRaises(ZeroDivisionError):
            safe_divide(5, 0)
        with self.assertRaises(TypeError):
            safe_divide("a", 2)

if __name__ == "__main__":
    unittest.main()
