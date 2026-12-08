# Question 7: Squares
# Squares.
# What is the output of this program?
# Each option below is the complete output, line by line.
#
# Option A:
# 1
# 4
# 9
# 16
#
# Option B:
# 2
# 4
# 6
#
# Option C:
# 1
# 4
# 9
#
# Option D:
# 1
# 2
# 3
#
# Answer: C (Option C)
# Explanation:
# - `i` starts at 1.
# - While `i <= 3` is True, it prints `i * i` and increments `i` by 1 (`i = i + 1`):
#   1. `i = 1` (`1 <= 3` True) -> prints `1 * 1` = 1, `i` becomes 2.
#   2. `i = 2` (`2 <= 3` True) -> prints `2 * 2` = 4, `i` becomes 3.
#   3. `i = 3` (`3 <= 3` True) -> prints `3 * 3` = 9, `i` becomes 4.
# - Next check: `i = 4` (`4 <= 3` False) -> loop stops.

i = 1
while i <= 3:
    print(i * i)
    i = i + 1