"""
Topic: Input Boolean Value
Task : Read a boolean given as text and print its value.
"""

s = input().strip()
value = s.lower() == "true"  # bool("False") would be True, so compare text
print(value)
