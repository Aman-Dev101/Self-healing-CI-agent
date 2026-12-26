def roman(s):
    v = {'I': 1, 'V': 5, 'X': 10}
    return sum(v[c] for c in s)
