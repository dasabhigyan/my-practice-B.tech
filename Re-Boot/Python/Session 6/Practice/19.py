# 19. How many are divisible by 7
#
# Problem Statement:
# Read n. Print how many numbers from 1 to n are divisible by 7.
#
# Input Format:
# One whole number n, 1 or more.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: the count.
#
# Example:
# Input:
#   50
# Output:
#   7
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Accepted · Passed all test cases)

# Write your solution here
n = int(input())
count = 0
for i in range(1, n + 1):
    if i % 7 == 0:
        count += 1
print(count)