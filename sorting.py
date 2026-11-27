"""
Assessment 3.7: Sorting Algorithms
Simple version: Bubble Sort on the letters of a full name (no user input)

Flow:
    1. Start with the full name.
    2. Build the unsorted array (letters only, duplicates discarded).
    3. Copy it and sort the copy with Bubble Sort.
    4. Display the unsorted array and the sorted array.
"""

# Step 1: the full name
full_name = "URSUS HELBERT NIZA"

# Step 2: build the unsorted array
# Spaces and symbols are excluded, and duplicate letters are discarded.
unsorted_array = []
for character in full_name.upper():
    if character.isalpha() and character not in unsorted_array:
        unsorted_array.append(character)

print("Full name:", full_name)
print("Unsorted array:", unsorted_array)
print()

# Step 3: sort a copy with Bubble Sort
sorted_array = unsorted_array.copy()
n = len(sorted_array)

for pass_number in range(1, n):
    swapped = False
    for i in range(n - pass_number):
        if sorted_array[i] > sorted_array[i + 1]:      # wrong order?
            sorted_array[i], sorted_array[i + 1] = sorted_array[i + 1], sorted_array[i]
            swapped = True
    print(f"Pass {pass_number:>2}: {' '.join(sorted_array)}")
    if not swapped:                                    # no swaps: already sorted
        break

# Step 4: display both arrays
print()
print("Unsorted array:", unsorted_array)
print("Sorted array:  ", sorted_array)
