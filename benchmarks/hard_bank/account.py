def transfer(balances, a, b, amount):
    result = balances
    result[a] -= amount
    result[b] += amount
    return result
