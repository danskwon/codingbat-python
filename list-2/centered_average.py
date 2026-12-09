# CodingBat - List-2: centered_average
# Problem: Return the "centered" average of an array of ints, which we'll say
#          is the mean average of the values, except ignoring the largest and
#          smallest values in the array. If there are multiple copies of the
#          smallest value, ignore just one copy, and likewise for the largest
#          value. Use int division to produce the final average. You may
#          assume that the array is length 3 or more.

# Mistakes: Left off the closing parenthesis on len(...), so Python reported a
#           syntax error one line later.
# Improvements: Stored the trimmed list once (trimmed = sorted(nums)[1:-1]) so
#               the slice isn't written twice.
# Use Cases: Scoring a competition by dropping the single highest and lowest
#            judge scores before averaging, so one outlier can't swing the
#            result.

def centered_average(nums):
    #sorted_nums = sorted(nums)
    #return sum(sorted_nums[1:-1]) // len(sorted_nums[1:-1])
    # Improvement from above by storing the trimmed list once
    trimmed = sorted(nums)[1:-1]
    return sum(trimmed) // len(trimmed)


if __name__ == "__main__":
    assert centered_average([1, 2, 3, 4, 100]) == 3, "centered_average([1, 2, 3, 4, 100]) should be 3"
    assert centered_average([1, 1, 5, 5, 10, 8, 7]) == 5, "centered_average([1, 1, 5, 5, 10, 8, 7]) should be 5"
    assert centered_average([-10, -4, -2, -4, -2, 0]) == -3, "centered_average([-10, -4, -2, -4, -2, 0]) should be -3"
    print("All tests passed")
