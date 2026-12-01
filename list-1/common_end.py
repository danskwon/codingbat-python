# Warmup-2: Exercise 1: common_end
# Problem Description: Given 2 arrays of ints, a and b, return True if they
# have the same first element or they have the same last element. Both arrays
# will be length 1 or more.
# Mistakes: None. The solution is correct.
# Improvements: The parentheses around (a[0] == b[0]) and (a[-1] == b[-1]) aren't
#               needed, since == already runs before or. Not wrong, just extra.
# Use Cases: Comparing two sequences for a shared starting or ending point, like
#            checking if two delivery routes start or end at the same location.

def common_end(a, b):
    return a[0] == b[0] or a[-1] == b[-1]


if __name__ == "__main__":
    assert common_end([1, 2, 3], [7, 3]) == True, "common_end([1, 2, 3], [7, 3]) should be True"
    assert common_end([1, 2, 3], [7, 3, 2]) == False, "common_end([1, 2, 3], [7, 3, 2]) should be False"
    assert common_end([1, 2, 3], [1, 3]) == True, "common_end([1, 2, 3], [1, 3]) should be True"
    print("All tests passed")
