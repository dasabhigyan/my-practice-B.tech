# 22. Predict the output
#
# Question:
# for i in range(0, 10, 3):
#     print(i)
#
# What is the output of this program?
# Each option below is the complete output, line by line.
# Options:
#   Option A: 0 / 3 / 6 / 9 / 12
#   Option B: 0 / 3 / 6 / 9
#   Option C: 3 / 6 / 9
#   Option D: 0 / 3 / 6
#
# Answer: Option B
# Explanation: range(0, 10, 3) starts at 0 and steps by 3 while less than 10, printing 0, 3, 6, and 9 (12 is not reached because the stop bound is 10).

for i in range(0, 10, 3):
    print(i)