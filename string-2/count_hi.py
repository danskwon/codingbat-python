# Warmup-2: Exercise 1: count_hi
# Problem: Return the number of times that the string "hi" appears anywhere
#          in the given string.

# Mistakes: Tried "for 'hi' in str" first, which isn't valid syntax — a for
#           loop needs a variable name to assign to, not a literal to match
#           against. Then, once using a sliding window, sliced str[i:i+1]
#           (1 character) instead of str[i:i+2] (2 characters) — same
#           stop-before slicing mistake as a few minutes earlier in this
#           session, worth double-checking on sight from now on.
# Improvements: None needed now. This is the standard sliding-window pattern:
#               walk i across every valid starting position and compare a
#               fixed-size slice to a target.
# Use Cases: Counting how often a specific short sequence occurs in a longer
#            one, like counting a search term's occurrences in a block of
#            text or counting a specific byte pattern in a data stream.

def count_hi(str):
    hi_count = 0
    for i in range(len(str) - 1):
        if 'hi' == str[i:i + 2]:
            hi_count += 1
    return hi_count


if __name__ == "__main__":
    assert count_hi(['abc hi ho']) == 1, "count_hi(['abc hi ho']) should be 1"
    assert count_hi(['ABChi hi']) == 2, "count_hi(['ABChi hi']) should be 2"
    assert count_hi([('hihi')]) == 2, "count_hi([('hihi')]) should be 2"
    print("All tests passed")
