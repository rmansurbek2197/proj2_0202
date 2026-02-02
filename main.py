# 6
def common_elements(a, b):
    return list(set(a) & set(b))

# 7
def sum_digits_in_text(text):
    return sum(int(ch) for ch in text if ch.isdigit())

# 8
def unique_list(lst):
    return list(set(lst))

# 9
def count_vowels(word):
    vowels = "aeiou"
    return sum(1 for ch in word.lower() if ch in vowels)

# 10
def merge_dicts(d1, d2):
    d = d1.copy()
    d.update(d2)
    return d
