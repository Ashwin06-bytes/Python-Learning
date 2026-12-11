"""
Topic: AP Term
Task : Given first two terms of an AP and N, print the Nth term.
"""

a1, a2, n = map(int, input().split())
d = a2 - a1
print(a1 + (n - 1) * d)
