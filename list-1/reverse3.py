# Warmup-2: Exercise 1: reverse3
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

def reverse3(nums):
    return nums[::-1]


if __name__ == "__main__":
    assert reverse3([1, 2, 3]) == [3, 2, 1], "reverse3([1, 2, 3]) should be [3, 2, 1]"
    assert reverse3([5, 11, 9]) == [9, 11, 5], "reverse3([5, 11, 9]) should be [9, 11, 5]"
    assert reverse3([7, 0, 0]) == [0, 0, 7], "reverse3([7, 0, 0]) should be [0, 0, 7]"
    print("All tests passed")
