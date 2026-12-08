# 25. Count the odd digits
#
# Problem Statement:
# Read a number. Print how many of its digits are odd.
#
# Input Format:
# One positive whole number.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: how many of its digits are odd.
#
# Example:
# Input:
#   12345
# Output:
#   3
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (6/6 tests passed · 19 ms · 3.3 MB)

# Write your solution here
n = int(input())
count = 0
while n > 0:
    if (n%10)%2 != 0:
        count += 1
    n = n//10
print(count)