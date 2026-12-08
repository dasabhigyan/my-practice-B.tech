# 11. Sum of 1 to n with for
#
# Problem Statement:
# Read n. Print the sum of the numbers from 1 to n. Use a for loop.
#
# Input Format:
# One whole number n, 1 or more.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: 1 + 2 + ... + n.
#
# Example:
# Input:
#   100
# Output:
#   5050
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB

# Write your solution here
n = int(input())
total = 0
for i in range(1,n+1):
    total+=i
print(total)