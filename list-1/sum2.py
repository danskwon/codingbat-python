# CodingBat - List-1: sum2
# Problem: Given an array of ints, return the sum of the first 2 elements in
# the array. If the array length is less than 2, just sum up the elements that
# exist, returning 0 if the array is length 0.

# Mistakes:
# Improvements: None needed; slicing past the end doesn't error, so nums[:2]
#               handles lists of length 0, 1, or more without any if checks.
# Use Cases: Totaling the first few items of a list that might be shorter than
#            expected, like adding the top two scores when fewer than two
#            players joined.

def sum2(nums):
    return sum(nums[:2])


if __name__ == "__main__":
    assert sum2([1, 2, 3]) == 3, "sum2([1, 2, 3]) should be 3"
    assert sum2([1, 1]) == 2, "sum2([1, 1]) should be 2"
    assert sum2([1, 1, 1, 1]) == 2, "sum2([1, 1, 1, 1]) should be 2"
    print("All tests passed")
