def calculate_discount(price, discount_percent):
 if discount_percent>=20:
    final_price= price-(discount_percent/100*price)
    return final_price
 else:
  return price
 
price=int(input("Enter the price of an item:"))
discount_percent=int(input("Enter the percentage discount on the item:"))
 
result=calculate_discount(price, discount_percent)
print(result)
    