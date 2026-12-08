# Question 5: The print is outside the loop
# The print is outside the loop.
# What is the output of this program?
# Each option below is the complete output, line by line.
#
# Option A:
# 4
#
# Option B:
# 2
# 3
# 4
#
# Option C:
# 3
#
# Option D:
# 5
#
# Answer: A (Option A)
# Explanation:
# - `i` starts at 1.
# - Inside `while i < 4:`, `i` increments by 1 each pass:
#   1. `i = 1` (`1 < 4` True) -> `i` becomes 2.
#   2. `i = 2` (`2 < 4` True) -> `i` becomes 3.
#   3. `i = 3` (`3 < 4` True) -> `i` becomes 4.
# - Next check: `i = 4` (`4 < 4` False) -> loop ends.
# - `print(i)` is not indented, so it runs once after the loop finishes and prints `4`.

i = 1
while i < 4:
    i = i + 1
print(i)