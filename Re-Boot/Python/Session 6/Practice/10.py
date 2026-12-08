# 10. Print 1 to n with for
#
# Problem Statement:
# Read n. Print the numbers from 1 to n. Use a for loop.
#
# Input Format:
# One whole number n, 1 or more.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# The numbers 1 to n, each on its own line.
#
# Example:
# Input:
#   5
# Output:
#   1
#   2
#   3
#   4
#   5
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (6/6 tests passed · 18 ms · 3.2 MB)
# Hint from class: To reach n, write range(1, n + 1).

# Write your solution here
n = int(input())

for i in range(1,n+1):
    print(i)