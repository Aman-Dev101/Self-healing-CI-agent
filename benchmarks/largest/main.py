def largest(n):
    best = 0
    for x in n:
        best = max(best, x)
    return best
