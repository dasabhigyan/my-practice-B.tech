# 30. Even numbers counting down
#
# Problem Statement:
# Read an even number n. Print the even numbers from n down to 2.
#
# Input Format:
# One even whole number n, 2 or more.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# The even numbers from n down to 2, each on its own line.
#
# Example:
# Input:
#   8
# Output:
#   8
#   6
#   4
#   2
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Last saved · 07 Dec 2026, 11:29 am · Accepted · Passed all test cases · 1 point · Easy)

# Write your solution here
n = int(input())
for i in range(n, 1, -1):
    if i % 2 == 0:
        print(i)