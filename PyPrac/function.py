def calculate_margin(price,cost):
    profit = price - cost
    margin = (profit / price) * 100
    return margin

print(calculate_margin(100, 60))

