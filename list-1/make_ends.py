# CodingBat - List-1: make_ends
# Problem: Given an array of ints, return a new array length 2 containing the
# first and last elements from the original array. The original array will be
# length 1 or more.

# Mistakes:
# Improvements: [nums[0], nums[-1]] builds the two-item list directly instead
#               of joining two one-item lists with +.
# Use Cases: Pulling the opening and closing values from a series, like a
#            stock's first and last price of the day.

def make_ends(nums):
    return [nums[0]] + [nums[-1]]


if __name__ == "__main__":
    assert make_ends([1, 2, 3]) == [1, 3], "make_ends([1, 2, 3]) should be [1, 3]"
    assert make_ends([1, 2, 3, 4]) == [1, 4], "make_ends([1, 2, 3, 4]) should be [1, 4]"
    assert make_ends([7, 4, 6, 2]) == [7, 2], "make_ends([7, 4, 6, 2]) should be [7, 2]"
    print("All tests passed")
