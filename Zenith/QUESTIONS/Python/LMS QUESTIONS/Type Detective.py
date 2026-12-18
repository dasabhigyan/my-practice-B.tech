# Question 134: Type Detective
# Read three space-separated tokens:
# 1. Convert the first token to an integer.
# 2. Convert the second token to a floating-point number and print it with
#    exactly 1 decimal place.
# 3. Keep the third token as plain text.
# Print all three values with their corresponding labels and types.
#
# Output Format:
# Integer value: <integer> , type: int
# Float value: <float with 1 decimal place> , type: float
# String value: <string> , type: str
#
# Example 1:
# Input:
# 42 3.14 hello
# Output:
# Integer value: 42 , type: int
# Float value: 3.1 , type: float
# String value: hello , type: str
#
# Example 2:
# Input:
# -5 -2.5 world
# Output:
# Integer value: -5 , type: int
# Float value: -2.5 , type: float
# String value: world , type: str
#
# Constraints:
# Three space-separated tokens: an integer (-10^6 <= x <= 10^6, may have
# leading zeros like "007"), a decimal (-1000.0 <= x <= 1000.0), and a word
# of 1-20 letters with no spaces.

# Read the three space-separated tokens as strings first
raw_int, raw_float, userStr = input().split()

# Convert the first two tokens to int and float
userInt = int(raw_int)
userFloat = float(raw_float)

# Print each value with exact spacing before and after the comma
print(f"Integer value: {userInt} , type: int")
print(f"Float value: {userFloat:.1f} , type: float")
print(f"String value: {userStr} , type: str")