# Warmup-2: Exercise 1: has23
# Problem: Given an int array length 2, return True if it contains a 2 or a 3.

# Mistakes: Checked nums[0] and nums[1] explicitly, which only works for a
#           fixed length-2 array and doesn't generalize. Also asked whether
#           nums[num] is valid inside "for num in nums" — it isn't, since num
#           is already the value, not a position (confirmed by printing it).
# Improvements: Use the "in" operator: 2 in nums or 3 in nums. It's shorter,
#               reads like the problem ("does it contain a 2 or 3"), and works
#               for any array length. A loop version also works:
#               for num in nums: if num == 2 or num == 3: return True,
#               then return False after the loop.
# Use Cases: Checking whether a specific value (an error code, a flag, a
#            target number) appears anywhere in a collection, like scanning
#            a list of status codes for any failure code.

def has23(nums):
    return 2 in nums or 3 in nums


if __name__ == "__main__":
    assert has23([2, 5]) == True, "has23([2, 5]) should be True"
    assert has23([4, 3]) == True, "has23([4, 3]) should be True"
    assert has23([4, 5]) == False, "has23([4, 5]) should be False"
    print("All tests passed")
