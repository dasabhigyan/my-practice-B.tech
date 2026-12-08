# Question 18: FizzBuzz
# Read a number. Print FizzBuzz if it is divisible by both 3 and 5, Fizz if only by 3, Buzz if only by 5, otherwise the number itself.
#
# Input:
# One whole number.
# Read each value with input() and do not print any prompt text.
#
# Output:
# One line: FizzBuzz, Fizz, Buzz, or the number itself.
#
# Example 1:
# Input:
# 15
# Output:
# FizzBuzz
#
# Example 2:
# Input:
# 9
# Output:
# Fizz
#
# Example 3:
# Input:
# 10
# Output:
# Buzz
#
# Example 4:
# Input:
# 7
# Output:
# 7

n = int(input())

if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")
elif n % 3 == 0:
    print("Fizz")
elif n % 5 == 0:
    print("Buzz")
else:
    print(n)