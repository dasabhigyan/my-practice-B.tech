"""
1. Find Modulo of positive numbers

Given two positive numbers x and y, calculate the remainder when x is divided 
by y without using the modulo (%) operator.
The result should be returned as a float and rounded to 1 decimal place.

INPUT:
Two positive numbers x and y, where x and y can be integers or floating-point numbers.

OUTPUT:
Print the remainder as a float, rounded to 1 decimal place.

Example 1:
Input:
20.5
6.2
Output:
1.9

Example 2:
Input:
3
5
Output:
3.0

Constraints:
x >= 0, y >= 0
"""

x = float(input())
y = float(input())

rem = x - int(x / y) * y
print(round(rem, 1))