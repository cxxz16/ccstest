# ccstest

A simple Python calculator project demonstrating basic arithmetic operations with comprehensive unit tests.

## Features

- Basic arithmetic operations: addition, subtraction, multiplication, division, and power
- Comprehensive unit test coverage
- Error handling for edge cases (e.g., division by zero)
- Clean, documented code following Python best practices

## Project Structure

```
ccstest/
├── calculator.py         # Main calculator implementation
├── test_calculator.py    # Unit tests
├── README.md            # This file
└── .gitignore          # Git ignore patterns
```

## Usage

### Running the Calculator Demo

```bash
python calculator.py
```

### Running Tests

Run all tests:
```bash
python -m unittest test_calculator.py
```

Run tests with verbose output:
```bash
python -m unittest test_calculator.py -v
```

Run specific test:
```bash
python -m unittest test_calculator.TestCalculator.test_add
```

## Example

```python
from calculator import Calculator

calc = Calculator()

result = calc.add(10, 5)        # Returns 15
result = calc.subtract(10, 5)   # Returns 5
result = calc.multiply(10, 5)   # Returns 50
result = calc.divide(10, 5)     # Returns 2.0
result = calc.power(10, 2)      # Returns 100
```

## Testing

The project includes comprehensive unit tests covering:
- Basic arithmetic operations
- Edge cases (zero values, negative numbers)
- Error conditions (division by zero)
- Floating-point precision

All tests use Python's built-in `unittest` framework.

## Requirements

- Python 3.6 or higher
- No external dependencies required