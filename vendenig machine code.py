# -----------------------------------------
# Vending Machine Program
# -----------------------------------------

# Available items in the vending machine
items = {
    1: {"name": "Water Bottle", "price": 2.00},
    2: {"name": "Soda Can", "price": 3.50},
    3: {"name": "Chocolate Bar", "price": 4.00},
    4: {"name": "Chips", "price": 2.50},
    5: {"name": "Juice Box", "price": 3.00}
}

def display_items():
    print("\n===== VENDING MACHINE MENU =====")
    for code, item in items.items():
        print(f"{code}. {item['name']} - {item['price']} SAR")
    print("================================")

def get_user_choice():
    while True:
        try:
            choice = int(input("Enter the item number you want to buy: "))
            if choice in items:
                return choice
            else:
                print("Invalid choice. Please select a valid item number.")
        except ValueError:
            print("Please enter a valid number.")

def process_payment(price):
    print(f"The price is {price} SAR.")
    inserted = 0.0

    while inserted < price:
        try:
            amount = float(input("Insert money (SAR): "))
            if amount > 0:
                inserted += amount
                print(f"Total inserted: {inserted} SAR")
            else:
                print("Please insert a positive amount.")
        except ValueError:
            print("Invalid input. Please insert a valid amount.")

    return inserted

def calculate_change(inserted, price):
    return round(inserted - price, 2)

def main():
    display_items()
    choice = get_user_choice()

    item = items[choice]
    print(f"\nYou selected: {item['name']}")

    inserted = process_payment(item["price"])
    change = calculate_change(inserted, item["price"])

    print("\nDispensing your item...")
    print(f"Enjoy your {item['name']}!")

    if change > 0:
        print(f"Your change: {change} SAR")

    print("\nThank you for using the vending machine!")

# Run the program
if __name__ == "__main__":
    main()