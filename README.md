# Python Programming Projects

This collection contains four command-line programs that demonstrate fundamental programming concepts including functions, loops, conditionals, and exception handling.

## Programs Included

### 1. ATM Simulator (`atm_simulator.py`)
A simple banking interface that allows users to check balance, deposit, and withdraw money.

**Features:**
- Check account balance
- Deposit money with validation
- Withdraw money with balance checking
- Custom exceptions for invalid amounts and insufficient funds
- Error handling for non-numeric input

**How to Run:**
```bash
python3 atm_simulator.py
```

**Key Concepts:**
- Custom exceptions (`InsufficientFundsError`, `InvalidAmountError`)
- While loop for menu system
- Try/except blocks for input validation
- Functions with proper documentation

---

### 2. Movie Theater Ticket Booking (`theater_booking.py`)
A seat reservation system for a single row of 10 theater seats.

**Features:**
- Visual seating chart display
- Book available seats
- Check seat availability
- Pre-booked seats demonstration
- Input validation for seat numbers

**How to Run:**
```bash
python3 theater_booking.py
```

**Key Concepts:**
- List manipulation (boolean seat states)
- IndexError handling for invalid seat numbers
- While loop for continuous booking
- User-friendly error messages

---

### 3. Inventory Restock Alert (`inventory_alerts.py`)
A stock monitoring system for retail shops that alerts when items need reordering.

**Features:**
- Stock level monitoring with color-coded alerts
- Critical (< 5 units), Low (5-10 units), Normal (> 10 units)
- Error detection for invalid data types
- Summary report generation
- Interactive item lookup

**How to Run:**
```bash
python3 inventory_alerts.py
```

**Key Concepts:**
- Dictionary iteration with `.items()`
- TypeError/ValueError handling for data validation
- Conditional logic for alert levels
- String formatting and reporting

---

### 4. Student Quiz Grader (`quiz_grader.py`)
An automated quiz grading system that compares student answers against an answer key.

**Features:**
- Grade quizzes with 5 multiple-choice questions
- Handle incomplete submissions (skipped questions)
- Calculate scores and percentages
- Generate letter grades
- Sample data for testing

**How to Run:**
```bash
python3 quiz_grader.py
```

**Key Concepts:**
- List comparison using loops
- IndexError handling for different list lengths
- For loop with range/zip for parallel iteration
- Score calculation and reporting

---

## Requirements

- Python 3.6 or higher
- No external libraries required (uses only standard library)

## General Features

All programs include:
- ✅ Input validation
- ✅ Comprehensive error handling
- ✅ User-friendly interface
- ✅ Clear documentation
- ✅ Professional formatting
- ✅ Exit options (Ctrl+C handling)

## Learning Objectives

These programs demonstrate:

1. **Functions**: Modular, reusable code with clear purposes
2. **Loops**: While loops for menus, for loops for iteration
3. **Conditionals**: Decision making based on user input and data
4. **Exception Handling**: Graceful error recovery and user feedback
5. **Data Structures**: Lists, dictionaries, and their manipulation
6. **Best Practices**: Code organization, documentation, and user experience

## Usage Tips

- Each program has an interactive menu system
- Use Ctrl+C to safely exit at any time
- Read on-screen prompts for input formats
- Try intentional errors to see exception handling in action

## Testing Suggestions

### ATM Simulator
- Try withdrawing more than available balance
- Try negative deposit amounts
- Enter non-numeric values

### Theater Booking
- Try booking seat number 15 (out of range)
- Try booking an already-booked seat
- Enter letters instead of numbers

### Inventory Alerts
- Observe how "out of stock" text is handled
- See negative stock values flagged
- Check different alert levels

### Quiz Grader
- Use sample data with skipped questions
- Try entering fewer answers than questions
- Test perfect score and failing score scenarios

---

**Author:** Created for Python programming education
**License:** MIT
**Purpose:** Educational demonstration of core programming concepts
