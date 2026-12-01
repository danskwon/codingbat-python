# Warmup-2: Exercise 1: max_end3
# Problem: Given an array of ints length 3, return a new array with the
# elements reversed.

# Mistakes: Tried nums[-1] + nums[1] + nums[0]. Each of these is a single
#           number, not a list, so + did addition (sum of the numbers)
#           instead of building a new list.
# Improvements: To concatenate into a list, every piece being added with +
#               must itself be a list. Single-item slices like nums[-1:]
#               keep the type as a list, where nums[-1] does not.
#               The general solution is nums[::-1], which uses a step of
#               -1 to reverse a list of any length.
# Use Cases: Reversing a sequence, like displaying a chat history newest-
#            first, or reversing a stack of recent actions for an undo
#            feature.

def max_end3(nums):
    return [max(nums[0], nums[-1])] * 3


if __name__ == "__main__":
    assert max_end3([1, 2, 3]) == [3, 3, 3], "max_end3([1, 2, 3]) should be [3, 3, 3]"
    assert max_end3([11, 5, 9]) == [11, 11, 11], "max_end3([11, 5, 9]) should be [11, 11, 11]"
    assert max_end3([2, 11, 3]) == [3, 3, 3], "max_end3([2, 11, 3]) should be [3, 3, 3]"
    print("All tests passed")
