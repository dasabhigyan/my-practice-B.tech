# 24. First digit
#
# Problem Statement:
# Read a number. Print its first digit.
#
# Input Format:
# One positive whole number.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: the first (leftmost) digit.
#
# Example:
# Input:
#   5392
# Output:
#   5
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (6/6 tests passed · 19 ms · 3.2 MB)

# Write your solution here
n = int(input())
while n > 0:
    a = n%10
    n = n//10
print(a)