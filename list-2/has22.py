# CodingBat - List-2: has22
# Problem: Given an array of ints, return True if the array contains a 2 next
#          to a 2 somewhere.

# Mistakes: Put the comparison in a bare return inside the loop, so the function
#           exited after checking only the first pair instead of continuing through
#           the list.
# Improvements: Use the search shape: if the pair matches, return True inside
#               the loop, and return False after the loop; also the list copy
#               wasn't needed since nothing is changed.
# Use Cases: Flagging a double-submitted order in a log by checking whether the
#            same order ID appears twice in a row.

def has22(nums):
    for i in range(len(nums) -1):
        if nums[i] == 2 and nums[i + 1] == 2:
            return True
    return False


if __name__ == "__main__":
    assert has22([1, 2, 2]) == True, "has22([1, 2, 2]) should be True"
    assert has22([1, 2, 1, 2]) == False, "has22([1, 2, 1, 2]) should be False"
    assert has22([2, 1, 2]) == False, "has22([2, 1, 2]) should be False"
    assert has22([2]) == False, "has22([args]) should be False"
    print("All tests passed")
