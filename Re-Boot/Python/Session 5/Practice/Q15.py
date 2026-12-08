# 15. Count the even digits
#
# Problem Statement:
# Read a number. Print how many of its digits are even.
#
# Input Format:
# One positive whole number.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: how many of its digits are even (0 counts as even).
#
# Example:
# Input:
#   24681
# Output:
#   4
#
# Constraints:
# Time limit: 2000 ms · Memory 256 MB (6/6 tests passed)

# Write your solution here
n = int(input())
cnt = 0
while n > 0:
    if (n%10)%2 == 0:
        cnt += 1
    n = n//10
print(cnt)