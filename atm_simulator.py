#!/usr/bin/env python3
"""
Automated ATM Simulator
A simple command-line banking interface with deposit and withdrawal functionality.
"""


class InsufficientFundsError(Exception):
    """Custom exception for insufficient funds"""

    pass


class InvalidAmountError(Exception):
    """Custom exception for invalid transaction amounts"""

    pass


def deposit(balance, amount):
    """
    Deposit money into the account.

    Args:
        balance: Current account balance
        amount: Amount to deposit

    Returns:
        Updated balance

    Raises:
        InvalidAmountError: If amount is negative or zero
    """
    if amount <= 0:
        raise InvalidAmountError("Deposit amount must be positive!")
    return balance + amount


def withdraw(balance, amount):
    """
    Withdraw money from the account.

    Args:
        balance: Current account balance
        amount: Amount to withdraw

    Returns:
        Updated balance

    Raises:
        InvalidAmountError: If amount is negative or zero
        InsufficientFundsError: If balance is insufficient
    """
    if amount <= 0:
        raise InvalidAmountError("Withdrawal amount must be positive!")
    if amount > balance:
        raise InsufficientFundsError(
            f"Insufficient funds! Your balance is ${balance:.2f}"
        )
    return balance - amount


def display_menu():
    """Display the ATM menu options"""
    print("\n" + "=" * 40)
    print("        ATM SIMULATOR")
    print("=" * 40)
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    print("=" * 40)


def main():
    """Main ATM simulation loop"""
    balance = 1000.00  # Starting balance

    print("Welcome to the ATM Simulator!")
    print(f"Your starting balance is: ${balance:.2f}")

    while True:
        display_menu()

        try:
            choice = input("Enter your choice (1-4): ").strip()

            if choice == "1":
                # Check Balance
                print(f"\nYour current balance is: ${balance:.2f}")

            elif choice == "2":
                # Deposit
                amount_str = input("Enter amount to deposit: $")
                amount = float(amount_str)
                balance = deposit(balance, amount)
                print(f"✓ Successfully deposited ${amount:.2f}")
                print(f"New balance: ${balance:.2f}")

            elif choice == "3":
                # Withdraw
                amount_str = input("Enter amount to withdraw: $")
                amount = float(amount_str)
                balance = withdraw(balance, amount)
                print(f"✓ Successfully withdrew ${amount:.2f}")
                print(f"New balance: ${balance:.2f}")

            elif choice == "4":
                # Exit
                print(f"\nThank you for using ATM Simulator!")
                print(f"Final balance: ${balance:.2f}")
                print("Goodbye!")
                break

            else:
                print("Invalid choice! Please enter 1, 2, 3, or 4.")

        except ValueError:
            print("Error: Please enter a valid number!")

        except InvalidAmountError as e:
            print(f"Error: {e}")

        except InsufficientFundsError as e:
            print(f"Error: {e}")

        except KeyboardInterrupt:
            print("\n\nTransaction cancelled. Returning to menu...")

        except Exception as e:
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
