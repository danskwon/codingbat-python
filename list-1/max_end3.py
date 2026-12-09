# CodingBat - List-1: max_end3
# Problem: Given an array of ints length 3, figure out which is larger, the
#          first or last element, and set all the other elements to be that
#          value.

# Mistakes:
# Improvements: max() picks the larger value without an if/else, and [x] * 3
#               builds a list of three copies in one step.
# Use Cases: Filling a fixed-size row with one value, like setting every slot
#            in a 3-day forecast to the higher of two boundary readings.

def max_end3(nums):
    return [max(nums[0], nums[-1])] * 3


if __name__ == "__main__":
    assert max_end3([1, 2, 3]) == [3, 3, 3], "max_end3([1, 2, 3]) should be [3, 3, 3]"
    assert max_end3([11, 5, 9]) == [11, 11, 11], "max_end3([11, 5, 9]) should be [11, 11, 11]"
    assert max_end3([2, 11, 3]) == [3, 3, 3], "max_end3([2, 11, 3]) should be [3, 3, 3]"
    print("All tests passed")
