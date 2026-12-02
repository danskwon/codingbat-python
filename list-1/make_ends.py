# Warmup-2: Exercise 1: make_ends
# Problem: Given an array of ints, return a new array length 2 containing the
# first and last elements from the original array. The original array will be
# length 1 or more.

# Mistakes:
# Improvements:
# Use Cases:

def make_ends(nums):
    return [nums[0]] + [nums[-1]]


if __name__ == "__main__":
    assert make_ends([1, 2, 3]) == [1, 3], "make_ends([1, 2, 3]) should be [1, 3]"
    assert make_ends([1, 2, 3, 4]) == [1, 4], "make_ends([1, 2, 3, 4]) should be [1, 4]"
    assert make_ends([7, 4, 6, 2]) == [7, 2], "make_ends([7, 4, 6, 2]) should be [7, 2]"
    print("All tests passed")
