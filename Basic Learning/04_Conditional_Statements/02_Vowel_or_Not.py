"""
Topic: Vowel or Not
Task : Check whether a character is a vowel.
"""

ch = input().strip().lower()
if ch in "aeiou":
    print("Vowel")
else:
    print("Not Vowel")
