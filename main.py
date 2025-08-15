import numpy as np

# 1) Create an array of linearly spaced elements between 0 and 9 (10 values total)
arr = np.linspace(0, 9, 10, dtype=int)   # -> [0 1 2 3 4 5 6 7 8 9]
print("Original 1D array:", arr)

# 2) Replace all odd numbers with -1 WITHOUT modifying the original
arr_odd_to_minus1 = arr.copy()
arr_odd_to_minus1[arr_odd_to_minus1 % 2 == 1] = -1
print("Odds replaced with -1 (copy):", arr_odd_to_minus1)
print("Original still unchanged:", arr)

# 3) Make a new array that is the original converted to 2D with two rows
arr_2d = arr.reshape(2, -1)   # shape (2,5)
print("2D array (2 rows):\n", arr_2d)

# 4) Iterate through the ORIGINAL array and compute sums
#    (a) sum of ALL elements using a loop
total = 0
for x in arr:
    total += x
print("Sum of all elements (loop):", total)

#    (b) If they meant "sum of all EVEN elements"
even_sum = 0
for x in arr:
    if x % 2 == 0:
        even_sum += x
print("Sum of even elements (loop):", even_sum)

# FYI: vectorized one-liners (not required, just handy)
# total_vec = arr.sum()
# even_sum_vec = arr[arr % 2 == 0].sum()
