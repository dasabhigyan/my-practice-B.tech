# P3: Read a number of minutes. Print the hours and the minutes left.
# Sample Input: 135
# Expected Output: 2 and 15

min = int(input())

hour = min//60
minute = min%60 

print(hour)
print(minute)