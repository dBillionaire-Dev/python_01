#!/usr/bin/env python3
"""
Inventory Restock Alert System
Track inventory levels and alert when items need reordering.
"""


def check_stock_levels(inventory_dict):
    """
    Check stock levels for all items and generate alerts.

    Args:
        inventory_dict: Dictionary with item names as keys and stock quantities as values

    Returns:
        Dictionary with alert levels for each item
    """
    alerts = {
        "CRITICAL": [],  # Stock < 5
        "LOW": [],  # Stock 5-10
        "NORMAL": [],  # Stock > 10
        "ERROR": [],  # Invalid data
    }

    print("\n" + "=" * 60)
    print("          INVENTORY STOCK LEVEL REPORT")
    print("=" * 60)
    print(f"{'Item':<25} {'Stock':<10} {'Status':<15}")
    print("-" * 60)

    # Loop through inventory using .items()
    for item, stock in inventory_dict.items():
        try:
            # Try to convert stock to integer (handles cases where it might be a string number)
            stock_value = int(stock)

            # Determine alert level based on stock quantity
            if stock_value < 0:
                status = "ERROR (Negative)"
                alerts["ERROR"].append(item)
            elif stock_value < 5:
                status = "CRITICAL"
                alerts["CRITICAL"].append(item)
            elif stock_value <= 10:
                status = "LOW"
                alerts["LOW"].append(item)
            else:
                status = "NORMAL"
                alerts["NORMAL"].append(item)

            print(f"{item:<25} {stock_value:<10} {status:<15}")

        except (TypeError, ValueError):
            # Handle cases where stock is not a valid number
            status = "ERROR (Invalid)"
            alerts["ERROR"].append(item)
            print(f"{item:<25} {str(stock):<10} {status:<15}")
            print(f"  → Error: Stock value '{stock}' is not a valid number")

    print("=" * 60)

    return alerts


def display_summary(alerts):
    """
    Display a summary of items needing attention.

    Args:
        alerts: Dictionary with alert levels
    """
    print("\n" + "=" * 60)
    print("          RESTOCK SUMMARY")
    print("=" * 60)

    if alerts["CRITICAL"]:
        print(
            f"\nCRITICAL - Immediate Reorder Required ({len(alerts['CRITICAL'])} items):"
        )
        for item in alerts["CRITICAL"]:
            print(f"  • {item}")

    if alerts["LOW"]:
        print(f"\nLOW - Reorder Soon ({len(alerts['LOW'])} items):")
        for item in alerts["LOW"]:
            print(f"  • {item}")

    if alerts["ERROR"]:
        print(f"\nERRORS - Data Issues ({len(alerts['ERROR'])} items):")
        for item in alerts["ERROR"]:
            print(f"  • {item} - Please verify stock data")

    if alerts["NORMAL"]:
        print(f"\nNORMAL - Adequate Stock ({len(alerts['NORMAL'])} items)")

    if not any(alerts.values()):
        print("\nNo items in inventory.")

    print("=" * 60)


def main():
    """Main inventory checking program"""
    print("🏪 Welcome to the Inventory Restock Alert System!")

    # Sample inventory with various stock levels and data issues
    inventory = {
        "Laptop Chargers": 3,  # CRITICAL
        "USB Cables": 8,  # LOW
        "Keyboards": 15,  # NORMAL
        "Mice": 2,  # CRITICAL
        "Monitor Stands": 25,  # NORMAL
        "Webcams": 6,  # LOW
        "Headphones": 0,  # CRITICAL
        "HDMI Cables": "12",  # String number (should handle)
        "Screen Protectors": "out of stock",  # Invalid data (TypeError)
        "Desk Lamps": 10,  # LOW (exactly 10)
        "Phone Cases": -5,  # ERROR (negative)
        "Laptop Bags": 50,  # NORMAL
    }

    # Check stock levels
    alerts = check_stock_levels(inventory)

    # Display summary
    display_summary(alerts)

    # Additional menu for user interaction
    print("\n" + "=" * 60)
    print("Options:")
    print("1. View full report again")
    print("2. Check specific item")
    print("3. Exit")
    print("=" * 60)

    while True:
        try:
            choice = input("\nEnter your choice (1-3): ").strip()

            if choice == "1":
                alerts = check_stock_levels(inventory)
                display_summary(alerts)

            elif choice == "2":
                item_name = input("Enter item name: ").strip()
                if item_name in inventory:
                    try:
                        stock = int(inventory[item_name])
                        print(f"\n{item_name}: {stock} units in stock")
                        if stock < 5:
                            print("Status: CRITICAL - Reorder immediately!")
                        elif stock <= 10:
                            print("Status: LOW - Consider reordering soon")
                        else:
                            print("Status: NORMAL - Adequate stock")
                    except (TypeError, ValueError):
                        print(
                            f"\n{item_name}: Invalid stock data - '{inventory[item_name]}'"
                        )
                else:
                    print(f"Item '{item_name}' not found in inventory.")

            elif choice == "3":
                print("\nThank you for using the Inventory Restock Alert System!")
                break

            else:
                print("Invalid choice! Please enter 1, 2, or 3.")

        except KeyboardInterrupt:
            print("\n\nExiting...")
            break

        except Exception as e:
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
