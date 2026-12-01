# Warmup-2: Exercise 1: rotate_left3
# Problem Description: Given an array of ints length 3, return an array with
# the elements "rotated left" so {1, 2, 3} yields {2, 3, 1}.
# Mistakes: Used nums[0] (a single item) instead of nums[:1] (a one-item list),
#           and tried nums[1:-1] which drops both the first and last item
#           instead of just the first.
# Improvements: When concatenating with +, both sides must be the same type.
#               Use a slice (nums[:1]) to get a one-item list, not an index
#               (nums[0]) which gives the bare item.
# Use Cases: Rotating a fixed-size sequence, like cycling the order of players
#            taking turns, or advancing a rotation schedule by one slot.

def rotate_left3(nums):
    return nums[1:] + nums[:1]


if __name__ == "__main__":
    assert rotate_left3([1, 2, 3]) == [2, 3, 1], "rotate_left3([1, 2, 3]) should be [2, 3, 1]"
    assert rotate_left3([5, 11, 9]) == [11, 9, 5], "rotate_left3([5, 11, 9]) should be [11, 9, 5]"
    assert rotate_left3([7, 0, 0]) == [0, 0, 7], "rotate_left3([7, 0, 0]) should be [0, 0, 7]"
    print("All tests passed")
