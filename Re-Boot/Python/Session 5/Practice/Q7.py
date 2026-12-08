"""
Question 7: Count the factors

n = 7
count = 0
i = 1
while i <= n:
    if n % i == 0:
        count = count + 1
    i = i + 1
print(count)

What is the output of this program?

Options:
Option A: 0
Option B: 2
Option C: 1
Option D: 7
"""

# --- Code Execution ---
n = 7
count = 0
i = 1

while i <= n:
    # Check if i divides 7 with zero remainder
    if n % i == 0:
        count = count + 1
    # Increment loop variable i
    i = i + 1

print(count)

# i = 1: 7 % 1 == 0 -> count becomes 1, i becomes 2
# i = 2: 7 % 2 == 1 -> skipped,         i becomes 3
# i = 3: 7 % 3 == 1 -> skipped,         i becomes 4
# i = 4: 7 % 4 == 3 -> skipped,         i becomes 5
# i = 5: 7 % 5 == 2 -> skipped,         i becomes 6
# i = 6: 7 % 6 == 1 -> skipped,         i becomes 7
# i = 7: 7 % 7 == 0 -> count becomes 2, i becomes 8
# Loop ends because i <= n is False (8 <= 7 is False)
# print(count) outputs: 2

# --- Final Answer ---
# Correct Option: Option B
# Output:
# 2