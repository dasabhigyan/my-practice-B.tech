# Question 26: First n multiples of 5
# Read n. Print the first n multiples of 5, using a while loop.
#
# Input:
# One whole number n (at least 1).
# Read each value with input() and do not print any prompt text.
#
# Output:
# 5, 10, 15, ... (n numbers), each on its own line.
#
# Example:
# Input:
# 4
# Output:
# 5
# 10
# 15
# 20

n = int(input())

i = 1
while i <= n:
    print(i * 5)
    i = i + 1