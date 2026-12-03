# Warmup-2: Exercise 1: cat_dog
# Problem: Return True if the string "cat" and "dog" appear the same number of
#          times in the given string.

# Mistakes: Loop bound was range(len(str) - 1) instead of range(len(str) - 2);
#           it passed only because the extra slice is too short to match.
# Improvements: Use str.count('cat') == str.count('dog'), or fix the bound to
#               len(str) - 2 for a 3-character window.
# Use Cases: Checking that every opening tag (like "<b>") has a matching
#            closing tag ("</b>") in an HTML email template before sending.

def cat_dog(str):
    return str.count('cat') == str.count('dog')


if __name__ == "__main__":
    assert cat_dog('catdog') == True, "cat_dog('catdog') should be True"
    assert cat_dog('catcat') == False, "cat_dog('catcat') should be False"
    assert cat_dog('1cat1cadodog') == True, "cat_dog('Icat1cadodog') should be True"
    print("All tests passed")
