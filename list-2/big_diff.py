# CodingBat - List-2: big_diff
# Problem: Given an array length 1 or more of ints, return the difference
#          between the largest and smallest values in the array. Note: the
#          built-in min(v1, v2) and max(v1, v2) functions return the smaller
#          or larger of two values.

# Mistakes: None; passes all cases, including a single element, all negatives,
#           and duplicates.
# Improvements: None needed; max() and min() on the whole list is the simplest
#               solution, and no loop is needed.
# Use Cases: Finding the temperature swing in a day's readings by subtracting
#            the lowest reading from the highest.

def big_diff(nums):
    return max(nums) - min(nums)


if __name__ == "__main__":
    assert big_diff([10, 3, 5, 6]) == 7, "big_diff([10, 3, 5, 6]) should be 7"
    assert big_diff([7, 2, 10, 9]) == 8, "big_diff([7, 2, 10, 9]) should be 8"
    assert big_diff([2, 10, 7, 2]) == 8, "big_diff([2, 10, 7, 2]) should be 8"
    assert big_diff([5]) == 0, "big_diff([5]) should be 0"
    assert big_diff([-3, -1]) == 2, "big_diff([-3, -1]) should be 2"
    print("All tests passed")
