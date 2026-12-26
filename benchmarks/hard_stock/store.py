def remove(stock, item, qty):
    stock[item] = stock.get(item, 0) - qty
