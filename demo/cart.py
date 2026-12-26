from discount import apply_discount

def total(prices, percent):
    return apply_discount(sum(prices), percent)