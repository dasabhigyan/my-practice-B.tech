# Question 15: Leap year
# Read a year. Print Leap year or Not a leap year. A leap year is divisible by 4 but not by 100, or it is divisible by 400.
#
# Input:
# One whole number: the year.
# Read each value with input() and do not print any prompt text.
#
# Output:
# One line: Leap year or Not a leap year.
#
# Example 1:
# Input:
# 2024
# Output:
# Leap year
#
# Example 2:
# Input:
# 1900
# Output:
# Not a leap year

year = int(input())

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap year")
else:
    print("Not a leap year")