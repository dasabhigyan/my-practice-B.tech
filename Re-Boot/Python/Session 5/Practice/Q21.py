# 21. Predict the output
#
# Question:
# n = 1000
# c = 0
# while n > 0:
#     c = c + 1
#     n = n // 10
# print(c)
#
# What is the output of this program?
# Options: A) 4 | B) 3 | C) 1 | D) 0
#
# Answer: A (4)
# Explanation: The loop counts how many times n = 1000 can be integer-divided by 10 before reaching 0 (4 digits -> 4 iterations).

n = 1000
c = 0
while n > 0:
    c = c + 1
    n = n // 10
print(c)