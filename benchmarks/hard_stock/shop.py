from store import remove

def sell(stock, item, qty):
    remove(stock, item, qty)
    return stock[item]
