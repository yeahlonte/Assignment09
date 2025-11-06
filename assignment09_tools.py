# File name: assignment09_tools.py
# Name: Delonte Roberts
# Date: 11-05-2025
# Class: CS3560

# 10 custom utility functions for Assignment 09


# 1️⃣
def is_even(num):
    """Return True if the number is even."""
    if not isinstance(num, int):
        raise TypeError("Input must be an integer.")
    return num % 2 == 0


# 2️⃣
def word_count(sentence):
    """Count words in a sentence."""
    if not isinstance(sentence, str):
        raise TypeError("Input must be a string.")
    words = sentence.strip().split()
    return len(words)


# 3️⃣
def reverse_string(text):
    """Reverse a string."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")
    return text[::-1]


# 4️⃣
def fahrenheit_to_celsius(f):
    """Convert Fahrenheit to Celsius."""
    if not isinstance(f, (int, float)):
        raise TypeError("Temperature must be numeric.")
    return round((f - 32) * 5/9, 2)


# 5️⃣
def celsius_to_fahrenheit(c):
    """Convert Celsius to Fahrenheit."""
    if not isinstance(c, (int, float)):
        raise TypeError("Temperature must be numeric.")
    return round((c * 9/5) + 32, 2)


# 6️⃣
def average(numbers):
    """Return the average of a list of numbers."""
    if not numbers:
        raise ValueError("List cannot be empty.")
    if not all(isinstance(n, (int, float)) for n in numbers):
        raise TypeError("All elements must be numeric.")
    return sum(numbers) / len(numbers)


# 7️⃣
def capitalize_words(sentence):
    """Capitalize each word in a sentence."""
    if not isinstance(sentence, str):
        raise TypeError("Input must be a string.")
    return " ".join(word.capitalize() for word in sentence.split())


# 8️⃣
def grade_letter(score):
    """Convert a numeric score to a letter grade."""
    if not isinstance(score, (int, float)):
        raise TypeError("Score must be numeric.")
    if score < 0 or score > 100:
        raise ValueError("Score must be between 0 and 100.")
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


# 9️⃣
def is_palindrome(text):
    """Check if a string reads the same backward."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


# 🔟
def safe_divide(a, b):
    """Divide two numbers safely (no zero division)."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Inputs must be numeric.")
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b
