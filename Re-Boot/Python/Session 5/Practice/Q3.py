"""
Question 3: Count the digits

n = 5038
count = 0
while n > 0:
    count = count + 1
    n = n // 10
print(count)

What is the output of this program?

Options:
Option A: 16
Option B: 3
Option C: 4
Option D: 5
"""

# --- Code Execution ---
n = 5038
count = 0

while n > 0:
    # Increment digit counter by 1 for each loop pass
    count = count + 1
    # Drop the last digit using integer (floor) division by 10
    n = n // 10

print(count)

# Iteration 1: n = 5038 (> 0) -> count becomes 1, n becomes 503
# Iteration 2: n = 503  (> 0) -> count becomes 2, n becomes 50
# Iteration 3: n = 50   (> 0) -> count becomes 3, n becomes 5
# Iteration 4: n = 5    (> 0) -> count becomes 4, n becomes 0
# Loop stops because n > 0 is False (0 > 0 is False)
# print(count) outputs: 4

# --- Final Answer ---
# Correct Option: Option C
# Output:
# 4