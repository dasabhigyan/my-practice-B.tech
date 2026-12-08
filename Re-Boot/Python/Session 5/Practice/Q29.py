# 29. Sum of the even digits
#
# Problem Statement:
# Read a number. Print the sum of its even digits.
#
# Input Format:
# One positive whole number.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: the sum of its even digits (0 if it has none).
#
# Example:
# Input:
#   1234
# Output:
#   6
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (6/6 tests passed · 19 ms · 3.3 MB)

# Write your solution here
n = int(input())
total = 0
while n > 0:
    if (n%10)%2 == 0:
        total += n%10
    n = n//10
print(total)