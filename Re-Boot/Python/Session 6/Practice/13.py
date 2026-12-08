# 12. Multiplication table with for
#
# Problem Statement:
# Read n. Print its multiplication table from 1 to 10. Use a for loop.
#
# Input Format:
# One whole number n.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# Ten lines in the form n x i = answer, for i from 1 to 10, with one space
# on each side of x and =, for example 6 x 1 = 6.
#
# Example:
# Input:
#   6
# Output:
#   6 x 1 = 6
#   6 x 2 = 12
#   6 x 3 = 18
#   6 x 4 = 24
#   6 x 5 = 30
#   6 x 6 = 36
#   6 x 7 = 42
#   6 x 8 = 48
#   6 x 9 = 54
#   6 x 10 = 60
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (6/6 tests passed · 19 ms · 3.2 MB)

# Write your solution here
n = int(input())
for i in range(1,11):
    print(f"{n} x {i} = {n*i}")