# Question 23: Predict the output
# What is the output of this program?
# Each option below is the complete output, line by line.
#
# Option A:
# False
# True
# True
#
# Option B:
# False
# True
# False
#
# Option C:
# True
# True
# False
#
# Option D:
# False
# False
# False
#
# Answer: B (Option B)
# Explanation:
# 1. `5 > 3 and 2 > 4` -> `True and False` evaluates to `False`.
# 2. `5 > 3 or 2 > 4` -> `True or False` evaluates to `True`.
# 3. `not 5 > 3` -> `not True` evaluates to `False`.

print(5 > 3 and 2 > 4)
print(5 > 3 or 2 > 4)
print(not 5 > 3)