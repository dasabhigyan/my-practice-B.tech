# 23. Predict the output
#
# Question:
# n = 246
# t = 0
# while n > 0:
#     t = t + (n % 10) * 2
#     n = n // 10
# print(t)
#
# What is the output of this program?
# Options: A) 6 | B) 24 | C) 12 | D) 492
#
# Answer: B (24)
# Explanation: Each digit of 246 is doubled and summed: (6 * 2) + (4 * 2) + (2 * 2) = 12 + 8 + 4 = 24.

n = 246
t = 0
while n > 0:
    t = t + (n % 10) * 2
    n = n // 10
print(t)