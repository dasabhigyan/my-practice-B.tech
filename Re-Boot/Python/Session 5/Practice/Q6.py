"""
Question 6: Factors

n = 12
i = 1
while i <= n:
    if n % i == 0:
        print(i)
    i = i + 1

What is the output of this program?
Each option below is the complete output, line by line.

Option A:
1
2
3
4
6

Option B:
12
6
4
3
2
1

Option C:
2
3
4
6

Option D:
1
2
3
4
6
12
"""

# --- Code Execution ---
n = 12
i = 1

while i <= n:
    # Check if i divides 12 evenly (remainder is 0)
    if n % i == 0:
        print(i)
    # Move to the next integer from 1 up to 12
    i = i + 1

# i = 1:  12 % 1 == 0  -> prints 1,  i becomes 2
# i = 2:  12 % 2 == 0  -> prints 2,  i becomes 3
# i = 3:  12 % 3 == 0  -> prints 3,  i becomes 4
# i = 4:  12 % 4 == 0  -> prints 4,  i becomes 5
# i = 5:  12 % 5 == 2  -> skipped,   i becomes 6
# i = 6:  12 % 6 == 0  -> prints 6,  i becomes 7
# i = 7..11: remainder != 0 -> skipped, i increments each time
# i = 12: 12 % 12 == 0 -> prints 12, i becomes 13
# Loop ends because i <= n is False (13 <= 12 is False)

# --- Final Answer ---
# Correct Option: Option D
# Output:
# 1
# 2
# 3
# 4
# 6
# 12