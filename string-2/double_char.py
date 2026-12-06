# Warmup-2: Exercise 1: double_char
# Problem: Given a string, return a string where for every char in the
#          original, there are two chars.

# Mistakes: None. The solution is correct.
# Improvements: Works as is. A shorter version exists using a list
#               comprehension + join: ''.join([c * 2 for c in str]), but
#               your loop version is just as valid and more explicit.
# Use Cases: Expanding or padding data per-element, like doubling each
#            character for a stretched visual effect or repeating each
#            sample in an audio/data stream for upsampling.

def double_char(str):
    new_str = ''
    for i in range(len(str)):
        double_str = str[i] * 2
        new_str += double_str
    return new_str


if __name__ == "__main__":
    assert double_char('The') == 'TThhee', "double_char('The') should be 'TThhee'"
    assert double_char('AAbb') == 'AAAAbbbb', "double_char('AAbb') should be 'AAAAbbbb'"
    assert double_char('Hi-There') == 'HHii--TThheerree', "double_char('Hi-There') should be 'HHii--TThheerree'"
    print("All tests passed")
