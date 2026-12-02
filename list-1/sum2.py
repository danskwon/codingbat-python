# Warmup-2: Exercise 1: sum2
# Problem: Given an array of ints, return the sum of the first 2 elements in
# the array. If the array length is less than 2, just sum up the elements that
# exist, returning 0 if the array is length 0.

# Mistakes:
# Improvements:
# Use Cases:

def sum2(nums):
    return sum(nums[:2])


if __name__ == "__main__":
    assert sum2([1, 2, 3]) == 3, "sum2([1, 2, 3]) should be 3"
    assert sum2([1, 1]) == 2, "sum2([1, 1]) should be 2"
    assert sum2([1, 1, 1, 1]) == 2, "sum2([1, 1, 1, 1]) should be 2"
    print("All tests passed")
