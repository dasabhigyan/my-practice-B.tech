# Question 138: Sum and Average of N Numbers
# Read an integer n, followed by n integers.
# Calculate and print:
# 1. The sum of all the integers.
# 2. The average of the integers, rounded to exactly 2 decimal places.
#
# If n is 0:
# - Print a sum of 0.
# - Print an average of 0.00.
# - Do not attempt to divide by zero.
#
# Output Format:
# Sum: <sum>
# Average: <average>
#
# Example 1:
# Input:
# 5
# 10 20 30 40 50
# Output:
# Sum: 150
# Average: 30.00
#
# Example 2:
# Input:
# 3
# -5 -10 -15
# Output:
# Sum: -30
# Average: -10.00
#
# Constraints:
# 0 <= n <= 10,000; -10^6 <= x <= 10^6

# Read the count of numbers n
n = int(input())

# Handle n == 0 without dividing by zero
if n == 0:
    print("Sum: 0")
    print("Average: 0.00")
else:
    # Read n integers from the next line
    num = list(map(int, input().split()))

    # Calculate total sum and average
    total = sum(num)
    avg = total / n

    # Print formatted sum and average with 2 decimal places
    print(f"Sum: {total}")
    print(f"Average: {avg:.2f}")