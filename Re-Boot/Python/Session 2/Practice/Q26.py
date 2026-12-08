# Question 26: Pass or fail
# Read marks. Print Pass if 40 or more, otherwise Fail.
#
# Input:
# One whole number: the marks.
# Read each value with input() and do not print any prompt text.
#
# Output:
# One word: Pass or Fail.
#
# Example:
# Input:
# 39
# Output:
# Fail

marks = int(input())

if marks >= 40:
    print("Pass")
else:
    print("Fail")