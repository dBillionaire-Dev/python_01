#!/usr/bin/env python3
"""
Movie Theater Ticket Booking System
Simulate booking seats in a single row of 10 theater seats.
"""


def display_seats(seats):
    """
    Display the current seating arrangement.

    Args:
        seats: List of booleans representing seat availability
    """
    print("\n" + "=" * 50)
    print("          THEATER SEATING CHART")
    print("=" * 50)
    print("  [SCREEN]")
    print()
    print("  Seat Number:  ", end="")
    for i in range(len(seats)):
        print(f"{i+1:3}", end=" ")
    print()
    print("  Seat Status:       ", end="")
    for seat in seats:
        if seat:
            print(" ❌ ", end="")  # Booked
        else:
            print(" ✓ ", end="")  # Available
    print()
    print("\n  ✓ = Available  |  = Booked")
    print("=" * 50)


def book_seat(seats, seat_number):
    """
    Book a seat in the theater.

    Args:
        seats: List of booleans representing seat availability
        seat_number: Seat number to book (1-based indexing)

    Returns:
        True if booking successful, False otherwise

    Raises:
        IndexError: If seat number is out of range
    """
    # Convert to 0-based index
    index = seat_number - 1

    # This will raise IndexError if index is out of range
    if seats[index]:
        print(f"Seat {seat_number} is already booked!")
        return False
    else:
        seats[index] = True
        print(f"Successfully booked seat {seat_number}!")
        return True


def get_available_count(seats):
    """Return the number of available seats"""
    return seats.count(False)


def main():
    """Main theater booking loop"""
    # Initialize 10 seats, all available (False = available, True = booked)
    seats = [False] * 10

    # Pre-book some seats for demonstration
    seats[2] = True  # Seat 3
    seats[5] = True  # Seat 6
    seats[8] = True  # Seat 9

    print("🎬 Welcome to the Movie Theater Ticket Booking System!")
    print("We have 10 seats available in this row.")

    while True:
        display_seats(seats)
        available = get_available_count(seats)
        print(f"\nSeats available: {available}/10")

        if available == 0:
            print("\nSorry, all seats are booked!")
            print("Please check back later or choose a different showtime.")
            break

        try:
            user_input = input(
                "\nEnter seat number to book (1-10), or 0 to exit: "
            ).strip()

            # Convert input to integer
            seat_number = int(user_input)

            # Check for exit condition
            if seat_number == 0:
                print("\n" + "=" * 50)
                print("Thank you for using our booking system!")
                print(f"Total seats booked in this session: {10 - available}")
                print("Enjoy the movie!")
                print("=" * 50)
                break

            # Validate seat number range
            if seat_number < 1 or seat_number > 10:
                raise IndexError("Seat number out of range")

            # Attempt to book the seat
            book_seat(seats, seat_number)

        except ValueError:
            print("Error: Please enter a valid number!")

        except IndexError:
            print("Error: Please choose a seat between 1 and 10.")

        except KeyboardInterrupt:
            print("\n\nBooking cancelled. Exiting...")
            break

        except Exception as e:
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
