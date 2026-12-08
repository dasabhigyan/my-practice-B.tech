# 4. Predict the output
#
# Question:
# for i in range(5, 0, -1):
#     print(i)
#
# What is the output of this program?
# Each option below is the complete output, line by line.
# Options:
#   Option A: 1 / 2 / 3 / 4 / 5
#   Option B: 4 / 3 / 2 / 1 / 0
#   Option C: 5 / 4 / 3 / 2 / 1
#   Option D: 5 / 4 / 3 / 2 / 1 / 0
#
# Answer: Option C
# Explanation: range(5, 0, -1) starts at 5, decrements by 1, and stops before 0 (5, 4, 3, 2, 1), printing each on a new line.

for i in range(5, 0, -1):
    print(i)