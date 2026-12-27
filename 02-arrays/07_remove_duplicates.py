# ============================================================
# File: 07_remove_duplicates.py
# Topic: Remove duplicates from a sorted array (in-place)
# ============================================================

def remove_duplicates(arr):
    """
    Removes duplicates from a sorted array in-place and returns the new length.

    Approach (Two Pointers):
    - Use one pointer (i) to track the position of unique elements
    - Another pointer (j) to scan the array
    - When a new unique element is found, place it at position i+1
    """
    if not arr:
        return 0

    i = 0   # pointer for unique elements

    for j in range(1, len(arr)):
        if arr[j] != arr[i]:
            i += 1
            arr[i] = arr[j]

    return i + 1   # new length of array with unique elements


arr = [1, 1, 2, 2, 3, 4, 4, 5]
new_length = remove_duplicates(arr)

print("New length:", new_length)
print("Array after removing duplicates:", arr[:new_length])


# -------------------- Practice Exercise --------------------
# Modify the function to work on an unsorted array (use extra space if needed)


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain how to remove duplicates from a sorted array in-place.
Use the code in 07_remove_duplicates.py.

Please explain clearly:
1. Why do we use two pointers here?
2. Step-by-step dry run with the example array
3. Time and space complexity
4. Why this method is preferred in interviews
5. How would you solve it if the array is not sorted?
6. Give 2 related problems
"""
****************************************************************************************************************************************************************************************************************
****************************************************************************************************************************************************************************************************************
Topic: 07. Remove Duplicates from a Sorted Array

1. Why do we use Two Pointers here?
We use the **Two Pointer Technique** to remove duplicates from a sorted array efficiently without using extra space.

- **Pointer i:** Tracks the position of the last unique element.
- **Pointer j:** Traverses the array to find the next unique element.
- When `arr[j] != arr[i]`, we increment `i` and copy `arr[j]` to `arr[i]`.
- Finally, we return `i + 1`, which represents the number of unique elements.

Since the array is sorted, duplicate elements are always next to each other.
****************************************************************************************************************************************************************************************************************
 2. Step-by-Step Dry Run with Example Array

**Input:**
```python
arr = [1, 1, 2, 2, 3, 4, 4, 5]
```

**Initial condition:**
- `i = 0`
- `j` starts from index 1.

| Step | i | j | arr[j] | Operation |
|---|---:|---:|---:|---|
| 1 | 0 | 1 | 1 | Duplicate, skip |
| 2 | 1 | 2 | 2 | Unique, update arr[1] |
| 3 | 1 | 3 | 2 | Duplicate, skip |
| 4 | 2 | 4 | 3 | Unique, update arr[2] |
| 5 | 3 | 5 | 4 | Unique, update arr[3] |
| 6 | 3 | 6 | 4 | Duplicate, skip |
| 7 | 4 | 7 | 5 | Unique, update arr[4] |

**Final Output:**
```text
New length: 5
Array after removing duplicates: [1, 2, 3, 4, 5]
```

The function returns `5` because there are five unique elements.
****************************************************************************************************************************************************************************************************************
 3. Time and Space Complexity

**Time Complexity: O(n)**

- We traverse the array only once.
- Each element is checked once.
- Therefore, the time complexity is O(n).

**Space Complexity: O(1)**

- We modify the original array.
- We do not use any additional data structure.
- Therefore, the extra space complexity is O(1).
****************************************************************************************************************************************************************************************************************
4. Why is This Method Preferred in Interviews?

The Two Pointer Technique is preferred in coding interviews because:

1. It is efficient and easy to understand.
2. It avoids using extra memory.
3. It modifies the array in-place.
4. It provides optimal O(n) time complexity.
5. It demonstrates problem-solving and logical thinking.

This approach is commonly used in array and string-related coding problems.
****************************************************************************************************************************************************************************************************************
 5. How Would You Solve It If the Array Is Not Sorted?

If the array is unsorted, duplicate elements may appear anywhere.

We can use a **Set** to track elements that have already appeared.

**Python Code:**

```python
def remove_duplicates(arr):
    seen = set()
    result = []

    for num in arr:
        if num not in seen:
            seen.add(num)
            result.append(num)

    return result


arr = [4, 2, 4, 1, 2, 3, 1]

unique_arr = remove_duplicates(arr)

print("Array after removing duplicates:", unique_arr)
```

**Output:**
```text
Array after removing duplicates: [4, 2, 1, 3]
```

**Complexity:**
- Time Complexity: O(n) on average.
- Space Complexity: O(n) because we use a set and a result list.
****************************************************************************************************************************************************************************************************************
6. Two Related Coding Problems

**Problem 1: Remove Element**

- Remove all occurrences of a given value from an array.
- Use the Two Pointer Technique.
- Return the new length of the array.

**Problem 2: Move Zeroes**

- Move all zeroes to the end of an array.
- Maintain the relative order of non-zero elements.
- Solve the problem using Two Pointers.

## Conclusion

Removing duplicates from a sorted array is a common array problem in Data Structures and Algorithms (DSA).
The Two Pointer Technique helps solve this problem efficiently with O(n) time complexity and O(1) extra space.
Understanding this approach is useful for solving array-based coding questions in technical interviews.

****************************************************************************************************************************************************************************************************************
****************************************************************************************************************************************************************************************************************
