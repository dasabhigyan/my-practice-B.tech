# 26. Count the factors
#
# Problem Statement:
# Read a number. Print how many factors it has.
#
# Input Format:
# One positive whole number.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: the number of factors.
#
# Example:
# Input:
#   12
# Output:
#   6
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Accepted! Solution passed all test cases.)

# Write your solution here
num = int(input())
count = 0
i = 1
while num >= i:
    if num%i == 0:
        count += 1
    i += 1
print(count)