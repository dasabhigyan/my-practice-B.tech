# Question 14: Grade from marks
# Read marks. Print the grade: 90 or more A, 75 or more B, 60 or more C, 40 or more D, otherwise F.
#
# Input:
# One whole number: the marks (0 to 100).
# Read each value with input() and do not print any prompt text.
#
# Output:
# One letter: A, B, C, D or F.
#
# Example:
# Input:
# 68
# Output:
# C

marks = int(input())

if marks >= 90:
    print("A")
elif marks >= 75:
    print("B")
elif marks >= 60:
    print("C")
elif marks >= 40:
    print("D")
else:
    print("F")