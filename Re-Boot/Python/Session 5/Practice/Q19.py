# 19. Exit question
#
# Question:
# Exit question. On paper, without running it.
#
# n = 305
# s = 0
# while n > 0:
#     s = s + n % 10
#     n = n // 10
# print(s)
#
# What is the output of this program?
# Options: A) 5 | B) 503 | C) 8 | D) 3
#
# Answer: C (8)
# Explanation: The loop adds each digit of 305 (5 + 0 + 3 = 8) and drops the last digit each time until n becomes 0.

n = 305
s = 0
while n > 0:
    s = s + n % 10
    n = n // 10
print(s)