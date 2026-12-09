# 22. Predict the output
#
# Question:
# c = 0
# for i in range(1, 4):
#     for j in range(i):
#         c = c + 1
# print(c)
#
# What is the output of this program?
# Each option below is the complete output, line by line.
# Options:
#   Option A: 9
#   Option B: 4
#   Option C: 3
#   Option D: 6
#
# Answer: Option D (6)
# Explanation: The outer loop runs for i = 1, 2, 3, and for each i the inner loop runs i times, incrementing c by 1 + 2 + 3 = 6 before print(c) outputs 6.

c = 0
for i in range(1, 4):
    for j in range(i):
        c = c + 1
print(c)