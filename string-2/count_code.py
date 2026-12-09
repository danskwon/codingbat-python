# CodingBat - String-2: count_code
# Problem: Return the number of times that the string "code" appears anywhere
#          in the given string, except we'll accept any letter for the 'd', so
#          "cope" and "cooe" count.

# Mistakes: None; passes all cases, including strings shorter than 4
#           characters.
# Improvements: When part of a match is a wildcard, check only the fixed
#               positions and join the checks with and.
# Use Cases: Counting product SKUs like "AB?-9" in an inventory export where
#            one character varies by color or size.

def count_code(str):
    count = 0
    for i in range(len(str) - 3):
        if str[i:i + 2] == 'co' and str[i + 3] == 'e':
            count += 1
    return count


if __name__ == "__main__":
    assert count_code('aaacodebbb') == 1, "count_code('aaacodebbb') should be 1"
    assert count_code('codexxcode') == 2, "count_code('codexxcode') should be 2"
    assert count_code('cozexxcope') == 2, "count_code('cozexxcope') should be 2"
    print("All tests passed")
