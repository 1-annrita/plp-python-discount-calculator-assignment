def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.
    If discount_percent is 20% or higher, apply discount.
    Otherwise, return the original price.
    """
    if discount_percent>=20:
        final_price=price*(100-discount_percent)/100
        return final_price
    
    else:
        return price
    
price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the discount percentage: "))
final_price = calculate_discount(price, discount_percent)


if discount_percent>=20:
    print(f"The final price after applying the discount: {final_price}")

else:
    print(f"Original price of {price} remains as price, no discount applied")