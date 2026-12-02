# P8: Read a number of seconds. Print the hours, minutes and seconds.
# Sample Input: 3725
# Expected Output: 1, 2 and 5

total_sec = int(input("Enter seconds: "))
hours = total_sec // 3600
rem_sec = total_sec % 3600
minutes = rem_sec // 60
seconds = rem_sec % 60
print(f"{hours}, {minutes} and {seconds}")