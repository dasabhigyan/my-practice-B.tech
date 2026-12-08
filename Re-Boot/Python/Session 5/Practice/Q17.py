# 17. Armstrong number
#
# Problem Statement:
# A three-digit number is an Armstrong number if the sum of the cubes of its
# digits equals the number. For example, 153 is one: 1 + 125 + 27 = 153.
# Read a number and print Armstrong or Not Armstrong.
#
# Input Format:
# One three-digit whole number.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: Armstrong or Not Armstrong.
#
# Examples:
# Example 1:
#   Input: 153
#   Output: Armstrong
#
# Example 2:
#   Input: 123
#   Output: Not Armstrong
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (7/7 tests passed · 19 ms · 3.3 MB)

# Write your solution here
n = int(input())
original = n
total = 0
while n > 0:
    total += ((n%10)**3)
    n = n//10
if original == total:
    print("Armstrong")
else:
    print("Not Armstrong")