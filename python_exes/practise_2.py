import pandas as pd

def calculate_order_c(unit_price, quantity, tax_rate=0.19):
    sub_total=unit_price * quantity
    tax_ammount=sub_total * tax_rate
    total_cost=sub_total + tax_ammount
    return round(total_cost, 2)


print(calculate_order_c(45.50, 12))     

# 1.2

