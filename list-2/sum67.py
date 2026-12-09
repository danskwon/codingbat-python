# CodingBat - List-2: sum67
# Problem: Return the sum of the numbers in the array, except ignore sections
#          of numbers starting with a 6 and extending to the next 7 (every 6
#          will be followed by at least one 7). Return 0 for no numbers.

# Mistakes: The cut kept the 6-to-7 section (trimmed[start:end]) instead of the
#           part after it; it needed trimmed[end + 1:], where the + 1 also
#           removes the 7 itself.
# Improvements: The copy (nums[:]) isn't strictly needed, since slicing and +
#               build new lists and never change nums.
# Use Cases: Stripping marked-off sections from a log, like dropping everything
#            between a "debug start" line and the next "debug end" line before
#            totaling the rest.

def sum67(nums):
    trimmed = nums[:]
    while 6 in trimmed:
        start = trimmed.index(6)
        end = trimmed.index(7, start)
        trimmed = trimmed[:start] + trimmed[end + 1:]
    return sum(trimmed)


if __name__ == "__main__":
    assert sum67([1, 2, 2]) == 5, "sum67([1, 2, 2]) should be 5"
    assert sum67([1, 2, 2, 6, 99, 99, 7]) == 5, "sum67([1, 2, 2, 6, 99, 99, 7]) should be 5"
    assert sum67([1, 1, 6, 7, 2]) == 4, "sum67([1, 1, 6, 7, 2]) should be 4"
    print("All tests passed")
