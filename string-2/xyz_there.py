# Warmup-2: Exercise 1: xyz_there
# Problem: Return True if the given string contains an appearance of "xyz"
#          where the xyz is not directly preceeded by a period (.). So "xxyz"
#          counts but "x.xyz" does not.

# Mistakes: Returned True by default and False on the first bad match, so
#           strings with no xyz passed and a later good xyz was never reached;
#           used find() instead of i, and i - 1 wraps to the end when i is 0.
# Improvements: Search shape: return True inside the loop when a good match is
#               found, return False after the loop; check i == 0 before
#               looking at str[i - 1].
# Use Cases: Finding a real "@" mention in chat text while skipping escaped
#            ones like "\@", so only genuine mentions trigger a notification.

def xyz_there(str):
    for i in range(len(str) - 2):
        if str[i:i + 3] == 'xyz':
            if i == 0 or str[i - 1] != '.':
                return True
    return False


if __name__ == "__main__":
    assert xyz_there('abcxyz') == True, "xyz_there('abcxyz') should be True"
    assert xyz_there('abc.xyz') == False, "xyz_there('abc.xyz') should be False"
    assert xyz_there('xyz.abc') == True, "xyz_there('xyz.abc') should be True"
    print("All tests passed")
