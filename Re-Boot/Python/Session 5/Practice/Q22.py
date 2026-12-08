# 22. Predict the output
#
# Question:
# n = 35
# i = 2
# while n % i != 0:
#     i = i + 1
# print(i)
#
# What is the output of this program?
# Options: A) 7 | B) 2 | C) 5 | D) 35
#
# Answer: C (5)
# Explanation: i starts at 2 and increments until it reaches the smallest number that evenly divides 35 (35 % 5 == 0), which is 5.

n = 35
i = 2
while n % i != 0:
    i = i + 1
print(i)