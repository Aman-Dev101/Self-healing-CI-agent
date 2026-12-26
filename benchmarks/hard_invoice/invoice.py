from tax import add_tax

def total(items):
    return add_tax(sum(items), 10)
