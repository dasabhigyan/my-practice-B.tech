# 13. Prime or not
#
# Problem Statement:
# Read a number. Print Prime or Not prime. A prime number has
# exactly two factors, 1 and itself.
#
# Input Format:
# One whole number, 2 or more.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: Prime or Not prime.
#
# Examples:
# Example 1:
#   Input: 13
#   Output: Prime
#
# Example 2:
#   Input: 15
#   Output: Not prime
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (7/7 tests passed)

# Write your solution here
n = int(input())
i = 1
count = 0
while i <= n:
    if n%i == 0:
        count += 1
    i+=1
if count == 2:
    print("Prime")
else:
    print("Not prime")