# CodingBat - List-2: count_evens
# Problem: Return the number of even ints in the given array. Note: the %
#          "mod" operator computes the remainder, e.g. 5 % 2 is 1.

# Mistakes: None; passes all cases, including empty lists, zero, and negative
#           numbers.
# Improvements: None needed; this is the standard counting pattern (count = 0,
#               loop, add 1 when the condition is true, return after the loop).
# Use Cases: Counting even-numbered house addresses in a delivery list to plan
#            which side of the street a route should cover first.

def count_evens(nums):
    even_count = 0
    for num in nums:
        if num % 2 == 0:
            even_count += 1
    return even_count


if __name__ == "__main__":
    assert count_evens([2, 1, 2, 3, 4]) == 3, "count_evens([2, 1, 2, 3, 4]) should be 3"
    assert count_evens([2, 2, 0]) == 3, "count_evens([2, 2, 0]) should be 3"
    assert count_evens([1, 3, 5]) == 0, "count_evens([1, 3, 5]) should be 0"
    print("All tests passed")
