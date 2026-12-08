# Question 4: Jump by 2
# Jump by 2.
# What is the output of this program?
# Each option below is the complete output, line by line.
#
# Option A:
# 1
# 3
# 5
# 7
# 9
#
# Option B:
# 2
# 4
# 6
# 8
#
# Option C:
# 2
# 4
# 6
# 8
# 10
# 12
#
# Option D:
# 2
# 4
# 6
# 8
# 10
#
# Answer: D (Option D)
# Explanation:
# - `i` starts at 2.
# - While `i <= 10` is True, it prints `i` and adds 2 (`i = i + 2`).
# - Iterations:
#   1. `i = 2` (`2 <= 10` True) -> prints 2, `i` becomes 4.
#   2. `i = 4` (`4 <= 10` True) -> prints 4, `i` becomes 6.
#   3. `i = 6` (`6 <= 10` True) -> prints 6, `i` becomes 8.
#   4. `i = 8` (`8 <= 10` True) -> prints 8, `i` becomes 10.
#   5. `i = 10` (`10 <= 10` True) -> prints 10, `i` becomes 12.
# - Next check: `i = 12` (`12 <= 10` False) -> loop stops.

i = 2
while i <= 10:
    print(i)
    i = i + 2