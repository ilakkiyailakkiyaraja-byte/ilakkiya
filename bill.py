menu = {"idli": 10, "dosa": 40, "vada": 12, "pongal": 35}
menu = {"idli": 10, "dosa": 40, "vada": 12, "pongal": 35}

def make_bill(order):
    total = 0
    for item, qty in order.items():
        if item in menu:
            total += menu[item] * qty
        else:
            print("Sorry, no", item)
    return total

print("Total: Rs", make_bill({"pongal": 2}))
