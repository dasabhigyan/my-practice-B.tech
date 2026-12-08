# 16. Largest digit
#
# Problem Statement:
# Read a number. Print its largest digit.
#
# Input Format:
# One positive whole number.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: the largest digit.
#
# Example:
# Input:
#   5392
# Output:
#   9
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (6/6 tests passed)

# Write your solution here
num = int(input())
l = []
while num > 0:
    a = num%10
    l.append(a)
    num = num//10
print(max(l))


#------------------------------------------------------------------------------------------------

num = int(input())
big = 0
while num > 0:
    if (num%10) > big:
        big = (num%10)
    num = num//10
print(big)