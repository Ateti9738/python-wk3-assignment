def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.
    
    Args:
        price (float): The original price of the item.
        discount_percent (float): The discount percentage.
        
    Returns:
        float: The final price after the discount, or the original price if the discount is less than 20%.
    """
    # Check if the discount is 20% or higher
    if discount_percent >= 20:
        # Calculate the discount amount
        discount_amount = price * (discount_percent / 100)
        # Calculate the final price
        final_price = price - discount_amount
        return final_price
    else:
        # If the discount is less than 20%, return the original price
        return price

# --- Main program execution ---

# Prompt the user for the original price and convert the input to a float
try:
    original_price = float(input("Enter the original price of the item: "))
    # Prompt the user for the discount percentage and convert the input to a float
    discount_rate = float(input("Enter the discount percentage (e.g., 25 for 25%): "))
    
    # Call the calculate_discount function with the user's input
    final_price = calculate_discount(original_price, discount_rate)

    # Print the result based on whether a discount was applied
    if final_price < original_price:
        print(f"The final price after the discount is: ${final_price:.2f}")
    else:
        print(f"No discount was applied. The original price is: ${original_price:.2f}")

except ValueError:
    print("Invalid input. Please enter valid numbers for the price and discount percentage.")

