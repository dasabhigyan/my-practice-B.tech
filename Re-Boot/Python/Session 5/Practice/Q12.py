# 12. All factors of a number
#
# Problem Statement:
# Read a number. Print all its factors, from smallest to largest.
#
# Input Format:
# One positive whole number.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# Every factor of the number, each on its own line, in increasing order.
#
# Example:
# Input:
#   18
# Output:
#   1
#   2
#   3
#   6
#   9
#   18
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB

# Write your solution here
n = int(input())
i = 1
while i <= n:
    if n%i == 0:
        print(i)
    i+=1