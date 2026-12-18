# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Safe Division (ZeroDivisionError))
# Score: 1/1 (4/4 Test Cases Passed)
# Synced: Friday, December 18, 2026 at 9:53 AM

num1=float(input("enter first number"))
num2=float(input("enter second number"))
result=num1/num2
try:
   print("result")
finally:
    print("cannot divide by zero")
