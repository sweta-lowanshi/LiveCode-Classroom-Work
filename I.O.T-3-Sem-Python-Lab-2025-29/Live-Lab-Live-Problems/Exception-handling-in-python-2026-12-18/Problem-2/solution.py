# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Valid Integer Input (ValueError))
# Score: 0.67/1 (2/3 Test Cases Passed)
# Synced: Friday, December 18, 2026 at 9:50 AM

# Write your Python solution below
try:
    age=int(input("enter your age:"))
    print("age:",age)
except ValueError:
    print("invalid input! please enter a valid number")