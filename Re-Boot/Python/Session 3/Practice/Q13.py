# Question 13: Multiplication table
# Read n. Print its table from 1 to 10, using a while loop.
#
# Input:
# One whole number n.
# Read each value with input() and do not print any prompt text.
#
# Output:
# Ten lines in the form `7 x 1 = 7`, from `n x 1` up to `n x 10`.
#
# Example:
# Input:
# 7
# Output:
# 7 x 1 = 7
# 7 x 2 = 14
# 7 x 3 = 21
# 7 x 4 = 28
# 7 x 5 = 35
# 7 x 6 = 42
# 7 x 7 = 49
# 7 x 8 = 56
# 7 x 9 = 63
# 7 x 10 = 70

n = int(input())

i = 1
while i <= 10:
    print(f"{n} x {i} = {n * i}")
    i = i + 1