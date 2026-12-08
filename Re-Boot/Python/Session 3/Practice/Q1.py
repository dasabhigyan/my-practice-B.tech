# Question 1: Count up
# Count up.
# What is the output of this program?
# Each option below is the complete output, line by line.
#
# Option A:
# 1
# 2
# 3
# 4
# 5
#
# Option B:
# 1
# 2
# 3
# 4
# 5
# 6
#
# Option C:
# 1
# 2
# 3
# 4
#
# Option D:
# 2
# 3
# 4
# 5
# 6
#
# Answer: A (Option A)
# Explanation:
# - `i` starts at 1.
# - While `i <= 5` is True, it prints `i` and increments `i` by 1 (`i = i + 1`).
# - This prints 1, 2, 3, 4, and 5 on separate lines. When `i` becomes 6, `6 <= 5` is False, so the loop stops.

i = 1
while i <= 5:
    print(i)
    i = i + 1