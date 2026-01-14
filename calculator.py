"""
Simple calculator module for basic arithmetic operations.
"""


class Calculator:
    """A basic calculator class that performs arithmetic operations."""

    def add(self, a, b):
        """Add two numbers and return the result."""
        return a + b

    def subtract(self, a, b):
        """Subtract b from a and return the result."""
        return a - b

    def multiply(self, a, b):
        """Multiply two numbers and return the result."""
        return a * b

    def divide(self, a, b):
        """Divide a by b and return the result."""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    def power(self, a, b):
        """Raise a to the power of b and return the result."""
        return a ** b


def main():
    """Example usage of the Calculator class."""
    calc = Calculator()
    
    print("Calculator Demo")
    print("-" * 40)
    print(f"10 + 5 = {calc.add(10, 5)}")
    print(f"10 - 5 = {calc.subtract(10, 5)}")
    print(f"10 * 5 = {calc.multiply(10, 5)}")
    print(f"10 / 5 = {calc.divide(10, 5)}")
    print(f"10 ^ 2 = {calc.power(10, 2)}")


if __name__ == "__main__":
    main()
