# Question 137: Fahrenheit to Celsius Converter
# Read a temperature in Fahrenheit. The temperature may include a decimal point.
# Convert the temperature to Celsius using the formula:
# C = (F - 32) * 5 / 9
# Print the Celsius equivalent formatted to exactly 1 decimal place.
#
# Output Format:
# <Celsius temperature>
# The value must always contain exactly 1 digit after the decimal point.
#
# Example 1:
# Input:
# 212
# Output:
# 100.0
#
# Example 2:
# Input:
# 98.6
# Output:
# 37.0
#
# Constraints:
# -500 <= F <= 1,000,000

# Read Fahrenheit temperature as float to handle both integers and decimals
f = float(input())

# Convert Fahrenheit to Celsius
c = (f - 32) * 5 / 9

# Print the Celsius result formatted to exactly 1 decimal place
print(f"{c:.1f}")