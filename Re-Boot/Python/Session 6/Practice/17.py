# 17. Odd numbers with a step of 2
#
# Problem Statement:
# Read n. Print the odd numbers from 1 to n, using range with a step of 2.
#
# Input Format:
# One whole number n, 1 or more.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# The odd numbers from 1 to n, each on its own line.
#
# Example:
# Input:
#   9
# Output:
#   1
#   3
#   5
#   7
#   9
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB

# Write your solution here
n = int(input())
for i in range(1,n+1,2):
    print(i)





#--------------------------------------------
# n = int(input())
for i in range(1,n+1):
    if i%2 != 0:
        print(i)   