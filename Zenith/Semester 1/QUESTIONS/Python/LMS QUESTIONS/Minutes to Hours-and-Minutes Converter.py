# Question 135: Minutes to Hours-and-Minutes Converter
# Read a non-negative integer representing a number of minutes.
# Convert the given number of minutes into:
# - The number of whole hours
# - The number of remaining minutes
#
# Output Format:
# <h> hours and <m> minutes
#
# Example 1:
# Input:
# 135
# Output:
# 2 hours and 15 minutes
#
# Example 2:
# Input:
# 45
# Output:
# 0 hours and 45 minutes
#
# Constraints:
# 0 <= m <= 1,000,000

# Read the total number of minutes as an integer
total_minutes = int(input())

# Calculate whole hours using floor division by 60
hours = total_minutes // 60

# Calculate remaining minutes using modulo 60
minutes = total_minutes % 60

# Print in the exact required format
print(f"{hours} hours and {minutes} minutes")