# P6: Read a two-digit number. Print the tens digit, the ones digit and their sum.
# Sample Input: 47
# Expected Output: 4, 7 and 11

num = int(input())
tens = num // 10
ones = num % 10
digit_sum = tens + ones
print(f"{tens}, {ones} and {digit_sum}")