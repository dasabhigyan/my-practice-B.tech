# Question 19: Exit question
# Exit question. On paper, without running it. Use a trace table.
# What is the output of this program?
#
# Option A:
# 12
#
# Option B:
# 9
#
# Option C:
# 15
#
# Option D:
# 10
#
# Answer: A (Option A)
# Explanation:
# - Trace table:
#   Start: `i = 3`
#   Pass 1: check `3 < 10` (True) -> `i = 3 + 3` -> `i` becomes 6
#   Pass 2: check `6 < 10` (True) -> `i = 6 + 3` -> `i` becomes 9
#   Pass 3: check `9 < 10` (True) -> `i = 9 + 3` -> `i` becomes 12
#   Loop check: `12 < 10` (False) -> exit loop
# - `print(i)` is outside the loop, so it prints the final value of `i`, which is `12`.

i = 3
while i < 10:
    i = i + 3
print(i)