# 24. Predict the output
#
# Question:
# t = 0
# for x in [2, 4, 6]:
#     t = t + x
# print(t)
#
# What is the output of this program?
# Options:
#   A: 6
#   B: 12
#   C: 246
#   D: 3
#
# Answer: Option B (12)
# Explanation: t starts at 0 and adds each element of [2, 4, 6] (0 + 2 + 4 + 6 = 12). Because print(t) is outside the loop, only the final sum 12 is printed.

t = 0
for x in [2, 4, 6]:
    t = t + x
print(t)