# 5. Floyd's triangle
#
# Problem Statement:
# Read n. Print Floyd's triangle with n rows: row i has i numbers, and the
# numbers keep counting up from 1 across the rows. Put one space after each number.
#
# Input Format:
# One whole number n, 1 or more.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# n rows; row i has the next i numbers, each number followed by one space.
#
# Example:
# Input:
#   4
# Output:
#   1
#   2 3
#   4 5 6
#   7 8 9 10
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB

# Write your solution here
n = int(input())
num = 1

for i in range(1, n + 1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()