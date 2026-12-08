# Question 21: Predict the output
# What is the output of this program?
#
# Option A:
# 20
#
# Option B:
# 16
#
# Option C:
# 64
#
# Option D:
# 32
#
# Answer: D (Option D)
# Explanation:
# - `i` starts at 1.
# - While `i <= 20` is True, `i` doubles (`i = i * 2`):
#   1. `i = 1` (`1 <= 20` True) -> `i` becomes 2.
#   2. `i = 2` (`2 <= 20` True) -> `i` becomes 4.
#   3. `i = 4` (`4 <= 20` True) -> `i` becomes 8.
#   4. `i = 8` (`8 <= 20` True) -> `i` becomes 16.
#   5. `i = 16` (`16 <= 20` True) -> `i` becomes 32.
# - Next check: `i = 32` (`32 <= 20` False) -> loop exits.
# - `print(i)` is outside the loop, so it prints the final value of `i`, which is `32`.

i = 1
while i <= 20:
    i = i * 2
print(i)