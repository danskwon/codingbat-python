# Warmup-2: Exercise 1: sum3
# Problem Description: Given an array of ints length 3, return the sum of all
# the elements.
# Mistakes: Used nums[num] inside "for num in nums", treating the value as if it
#           were a position. With this loop style, num is already the value, so
#           indexing into nums again either grabs the wrong item or crashes.
# Improvements: Use "total += num" directly. Rule: "for num in nums" gives
#               values, "for i in range(len(nums))" gives positions, only index
#               with nums[i] when using the second style.
# Use Cases: Totaling a fixed, small set of values, like adding up three test
#            scores or three line items on a receipt. sum(nums) is the
#            built-in shortcut for this in real code.

def sum3(nums):
    total = 0
    for num in nums:
        total += num
    return total
    # return sum(nums)  # built-in shortcut w/o loop


if __name__ == "__main__":
    assert sum3([1, 2, 3]) == 6, "sum3([1, 2, 3]) should be 6"
    assert sum3([5, 11, 2]) == 18, "sum3([5, 11, 2]) should be 18"
    assert sum3([7, 0, 0]) == 7, "sum3([7, 0, 0]) should be 7"
    print("All tests passed")
