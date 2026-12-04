# Warmup-2: Exercise 1: end_other
# Problem: Given two strings, return True if either of the strings appears at
#          the very end of the other string, ignoring upper/lower case
#          differences (in other words, the computation should not be "case
#          sensitive"). Note: s.lower() returns the lowercase version of a
#          string.

# Mistakes: Couldn't break the problem into steps on my own; needed the plan
#           laid out, then wrote the code from it.
# Improvements: Use b.lower() instead of str.lower(b); same result, and it's
#               the form most Python code uses.
# Use Cases: Checking whether an uploaded file name ends with an allowed
#            extension like ".PDF" or ".pdf" regardless of case.

def end_other(a, b):
    return b.lower() == a[-len(b):].lower() or a.lower() == b[-len(a):].lower()


if __name__ == "__main__":
    assert end_other('Hiabc', 'abc') == True, "end_other('Hiabc', 'abc') should be True"
    assert end_other('AbC', 'HiaBc') == True, "end_other('AbC', 'HiaBc') should be True"
    assert end_other('abc', 'abXabc') == True, "end_other('abc', 'abXabc') should be True"
    print("All tests passed")
