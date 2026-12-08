    # Question 2: How many times does it print?
# How many times does it print Hi?
#
# Option A:
# 3 times
#
# Option B:
# 2 times
#
# Option C:
# Forever
#
# Option D:
# 4 times
#
# Answer: A (Option A)
# Explanation:
# - `i` starts at 0.
# - Loop runs while `i < 3` is True:
#   1. `i = 0` (`0 < 3` is True) -> prints "Hi", `i` becomes 1.
#   2. `i = 1` (`1 < 3` is True) -> prints "Hi", `i` becomes 2.
#   3. `i = 2` (`2 < 3` is True) -> prints "Hi", `i` becomes 3.
# - Next check: `i = 3` (`3 < 3` is False) -> loop ends.
# - Total prints: 3 times.

i = 0
while i < 3:
    print("Hi")
    i = i + 1   