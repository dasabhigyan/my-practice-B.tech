# 26. Predict the output
#
# Question:
# c = 0
# for i in range(1, 11):
#     if i % 3 == 0:
#         c = c + 1
# print(c)
#
# What is the output of this program?
# Options:
#   A: 3
#   B: 10
#   C: 18
#   D: 4
#
# Answer: Option A (3)
# Explanation: range(1, 11) checks numbers from 1 to 10. The multiples of 3 in that range are 3, 6, and 9 (3 numbers total), so c reaches 3 and print(c) outputs 3.

c = 0
for i in range(1, 11):
    if i % 3 == 0:
        c = c + 1
print(c)