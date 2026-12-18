# ==============================================================================
# PROBLEM 644: Add Two Numbers
# ==============================================================================
# Problem Statement:
# Given two integers a and b, calculate and output their sum (a + b).
# Read the two values from the input and print the result of adding them together.
#
# Input Format:
# The input consists of two integers a and b, provided on separate lines.
#
# Output Format:
# Print a single integer representing the calculated sum a + b.
#
# Constraints:
# 0 <= a <= 10^9
# 0 <= b <= 10^9
#
# Example 1:
# Input:
# 3
# 5
# Output:
# 8
#
# Example 2:
# Input:
# 0
# 0
# Output:
# 0
#
# Explanation:
# 1. input() reads a line from standard input as a string, and int() converts it
#    into an integer so mathematical addition can be performed instead of string
#    concatenation.
# 2. The + operator adds the two integer values together, and print() outputs
#    the final result.
# ==============================================================================

a = int(input())
b = int(input())

# ── Write your solution here ──
print(a+b)