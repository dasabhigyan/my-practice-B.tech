# ==============================================================================
# PROBLEM 643: Calculating Function
# ==============================================================================
# Problem Statement:
# For a given positive integer n, compute the value of the function f(n)
# defined as follows:
# f(n) = 1 - 2 + 3 - 4 + 5 - 6 + ... + (-1)^(n+1) * n
#
# In this sequence, every odd integer from 1 to n is added, and every even
# integer from 1 to n is subtracted. Calculate and output the final value of
# f(n).
#
# Input Format:
# The input contains a single integer n.
#
# Output Format:
# Print a single integer representing the calculated value of f(n).
#
# Constraints:
# 1 <= n <= 10^9
# Time limit: 2000 ms · Memory: 256 MB
#
# Example 1:
# Input:
# 4
# Output:
# -2
# Explanation: For n = 4, evaluating f(4) = 1 - 2 + 3 - 4 yields -2.
#
# Example 2:
# Input:
# 5
# Output:
# 3
# Explanation: For n = 5, evaluating f(5) = 1 - 2 + 3 - 4 + 5 yields 3.
#
# Example 3:
# Input:
# 1
# Output:
# 1
#
# Notes / Approach:
# - Your commented loop approach (1 to n) works for small inputs, but when
#   n is up to 10^9, looping 10^9 times is too slow (Time Limit Exceeded).
# - Better O(1) approach: Group consecutive pairs (1 - 2) = -1, (3 - 4) = -1...
#   * If n is even: there are n // 2 pairs of -1, so ans = -(n // 2).
#   * If n is odd:  same as (n - 1) plus n, so ans = -(n // 2) + n.
# ==============================================================================

n = int(input())

# ── Write your solution here ──

#This is partially correct

# total = 0
# for i in range(1,n+1):
#     if i%2 == 0:
#         total -= i
#     else:
#         total += i
# print(total)

# better way
if n % 2 == 0:
    ans = -(n // 2)
else:
    ans = -(n // 2) + n
print(ans)