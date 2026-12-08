# Question 28: Cold, pleasant or hot
# Read a temperature. Print Cold if below 15, Pleasant from 15 to 30, Hot above 30.
#
# Input:
# One whole number: the temperature.
# Read each value with input() and do not print any prompt text.
#
# Output:
# One word: Cold, Pleasant or Hot.
#
# Example:
# Input:
# 30
# Output:
# Pleasant

temp = int(input())

if temp < 15:
    print("Cold")
elif temp <= 30:
    print("Pleasant")
else:
    print("Hot")