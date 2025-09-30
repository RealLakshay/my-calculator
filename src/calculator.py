```python
"""
Calculator Module - Basic arithmetic operations
Extended with extra math functions
"""

def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract b from a"""
    return a - b

def multiply(a, b):
    """Multiply two numbers with validation and error handling"""
    if any(not isinstance(x, (int, float)) for x in (a, b)):
        raise TypeError("Both inputs must be integers or floats")
    
    outcome = a * b
    print(f"[MUL] {a} * {b} = {outcome}")
    return outcome

def divide(a, b):
    """Safely divide a by b with checks"""
    # Validate input types
    for value in (a, b):
        if not isinstance(value, (int, float)):
            raise TypeError("Division only supports int or float values")
    
    # Zero division guard
    if b == 0:
        raise ValueError(f"Attempted {a} / {b} → division by zero is not allowed")

    quotient = float(a) / float(b)  # Force float division for consistency
    print(f"[DIV] {a} divided by {b} gives {quotient}")
    return quotient

def power(base, exp):
    """Raise base to the power of exp"""
    if not all(isinstance(x, (int, float)) for x in (base, exp)):
        raise TypeError("Power requires numeric inputs")
    return base ** exp

def root(number, degree=2):
    """Find the degree-th root of a number (default: square root)"""
    if not isinstance(number, (int, float)) or not isinstance(degree, (int, float)):
        raise TypeError("Root requires numeric inputs")
    if degree == 0:
        raise ValueError("Root degree cannot be zero")
    if number < 0 and degree % 2 == 0:
        raise ValueError("Even root of a negative number is undefined")
    return number ** (1/degree)


if __name__ == "__main__":
    print("🧮 Calculator Module")
    print(f"2 + 3 = {add(2, 3)}")
    print(f"5 - 2 = {subtract(5, 2)}")
    print(f"3 * 4 = {multiply(3, 4)}")
    print(f"10 / 2 = {divide(10, 2)}")
    print(f"2 ^ 5 = {power(2, 5)}")
    print(f"Square root of 16 = {root(16)}")

