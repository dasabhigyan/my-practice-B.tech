# 4. How many times does the inner line run?
#
# Question:
# How many times does the inner line run?
#
# count = 0
# for i in range(3):
#     for j in range(4):
#         count = count + 1
# print(count)
#
# What is the output of this program?
# Options:
#   A: 12
#   B: 4
#   C: 3
#   D: 7
#
# Answer: Option A (12)
# Explanation: The outer loop runs 3 times (range(3)) and the inner loop runs 4 times per outer iteration (range(4)), so count = count + 1 runs 3 * 4 = 12 times and print(count) outputs 12.

count = 0
for i in range(3):
    for j in range(4):
        count = count + 1
print(count)