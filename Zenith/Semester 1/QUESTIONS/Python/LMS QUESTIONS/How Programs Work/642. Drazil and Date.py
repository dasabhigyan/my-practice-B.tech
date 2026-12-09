# ==============================================================================
# PROBLEM 642: Drazil and Date
# ==============================================================================
# Problem Statement:
# Drazil starts at point (0, 0) on a two-dimensional grid. He wants to reach
# the destination coordinates (a, b) in *exactly* s steps. In each step, Drazil
# moves one unit in one of the four cardinal directions (up, down, left, or
# right).
# Determine if it is possible for Drazil to reach (a, b) in exactly s steps.
#
# Input Format:
# The input consists of three space-separated integers a, b, and s,
# representing the target x-coordinate, target y-coordinate, and the exact
# number of steps allowed, respectively.
#
# Output Format:
# Print "Yes" if Drazil can reach (a, b) in exactly s steps, or "No"
# otherwise.
#
# Constraints:
# -10^9 <= a <= 10^9
# -10^9 <= b <= 10^9
# 0 <= s <= 2 * 10^9
# Time limit: 2000 ms · Memory: 256 MB
#
# Example 1:
# Input:
# 2 2 4
# Output:
# Yes
# Explanation: The minimum Manhattan distance to reach (2, 2) from (0, 0) is
# |2| + |2| = 4 steps. Moving right twice and up twice reaches (2, 2) in
# exactly 4 steps, so the output is "Yes".
#
# Example 2:
# Input:
# 0 0 1
# Output:
# No
# Explanation: Reaching (0, 0) in 1 step is impossible because moving 1 step
# takes Drazil away from the origin, requiring at least 2 steps to return.
#
# Notes / Approach:
# - Your commented `s == c` check only allows reaching (a, b) along the
#   minimum Manhattan distance c = abs(a) + abs(b).
# - Extra steps can be taken in pairs by stepping back and forth (e.g., right
#   then left = +2 steps), so any s >= c with the same parity as c is valid.
# ==============================================================================

a, b, s = map(int, input().split())

# ── Write your solution here ──
# c = abs(a) + abs(b)
# if s == c:
#     print("Yes")
# else:
#     print("No")

# better way
c = abs(a) + abs(b)
if s >= c and (s - c) % 2 == 0:
    print("Yes")
else:
    print("No")