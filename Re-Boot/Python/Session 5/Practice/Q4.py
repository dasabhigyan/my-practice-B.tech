"""
Question 4: Sum of digits

n = 472
total = 0
while n > 0:
    total = total + n % 10
    n = n // 10
print(total)

What is the output of this program?

Options:
Option A: 2
Option B: 11
Option C: 274
Option D: 13
"""

# --- Code Execution ---
n = 472
total = 0

while n > 0:
    # Add the rightmost digit (n % 10) to total
    total = total + n % 10
    # Drop the rightmost digit using floor division (// 10)
    n = n // 10

print(total)

# Iteration 1: n = 472 (> 0) -> adds 2 to total (total = 2),   n becomes 47
# Iteration 2: n = 47  (> 0) -> adds 7 to total (total = 9),   n becomes 4
# Iteration 3: n = 4   (> 0) -> adds 4 to total (total = 13),  n becomes 0
# Loop ends because n > 0 is False (0 > 0 is False)
# print(total) outputs: 13

# --- Final Answer ---
# Correct Option: Option D
# Output:
# 13