# CodingBat - List-2: sum13
# Problem: Return the sum of the numbers in the array, returning 0 for an empty
#          array. Except the number 13 is very unlucky, so it does not count
#          and numbers that come immediately after a 13 also do not count.

# Mistakes: nums[i - 1] at i == 0 wraps around to the last element, so a 13 at
#           the end made the first number get skipped; earlier attempts had the
#           wrong loop bound and returned early at a 13.
# Improvements: Guard the first position with (i == 0 or nums[i - 1] != 13),
#               parentheses required so and/or group correctly.
# Use Cases: Totaling a list of order amounts while ignoring a flagged entry
#            and the entry right after it, like a refund marker and the
#            adjustment line that follows it.

def sum13(nums):
    # Solution as problem is written
    #total = 0
    #for i in range(len(nums)):
    #    if nums[i] != 13 and (i == 0 or nums[i - 1] != 13):
    #        total += nums[i]
    #return total
    # Solution using a flag
    total = 0
    skip = False
    for num in nums:
        if num == 13:
            skip = True
        elif skip:
            skip = False
        else:
            total += num
    return total



if __name__ == "__main__":
    assert sum13([1, 2, 2, 1]) == 6, "sum13([1, 2, 2, 1]) should be 6"
    assert sum13([1, 1]) == 2, "sum13([1, 1]) should be 2"
    assert sum13([1, 2, 2, 1, 13]) == 6, "sum13([1, 2, 2, 1, 13]) should be 6"
    assert sum13([]) == 0, "sum13([]) should be 0"
    assert sum13([13]) == 0, "sum13([13]) should be 0"
    assert sum13([13, 13]) == 0, "sum13([13, 13]) should be 0"
    assert sum13([1, 13, 2, 13]) == 1, "sum13([1, 13, 2, 13]) should be 1"
    assert sum13([1, 13, 3, 13, 4, 5]) == 6, "sum13([1, 13, 3, 13, 4, 5]) should be 6"
    assert sum13([13, 1, 2, 3]) == 5, "sum13([13, 1, 2, 3]) should be 5"
    print("All tests passed")
