import math
from typing import Any


class CalculatorToolset:
    """Calculator toolset for performing mathematical operations"""

    def add(self, a: float, b: float) -> str:
        """Add two numbers together

        Args:
            a: First number
            b: Second number

        Returns:
            str: The sum of a and b
        """
        result = a + b
        return str(result)

    def subtract(self, a: float, b: float) -> str:
        """Subtract second number from first number

        Args:
            a: First number
            b: Second number

        Returns:
            str: The difference of a and b
        """
        result = a - b
        return str(result)

    def multiply(self, a: float, b: float) -> str:
        """Multiply two numbers together

        Args:
            a: First number
            b: Second number

        Returns:
            str: The product of a and b
        """
        result = a * b
        return str(result)

    def divide(self, a: float, b: float) -> str:
        """Divide first number by second number

        Args:
            a: The dividend (number to be divided)
            b: The divisor (number to divide by)

        Returns:
            str: The quotient of a divided by b
        """
        if b == 0:
            return "Error: Division by zero is not allowed"
        result = a / b
        return str(result)

    def power(self, base: float, exponent: float) -> str:
        """Raise a number to a power

        Args:
            base: The base number
            exponent: The exponent to raise the base to

        Returns:
            str: The result of base raised to exponent
        """
        result = math.pow(base, exponent)
        return str(result)

    def square_root(self, number: float) -> str:
        """Calculate the square root of a number

        Args:
            number: The number to find the square root of

        Returns:
            str: The square root of the number
        """
        if number < 0:
            return "Error: Cannot calculate square root of a negative number"
        result = math.sqrt(number)
        return str(result)

    def percentage(self, value: float, percent: float) -> str:
        """Calculate a percentage of a value

        Args:
            value: The base value
            percent: The percentage to calculate

        Returns:
            str: The percentage result
        """
        result = (value * percent) / 100
        return str(result)

    def get_tools(self) -> dict[str, Any]:
        """Return dictionary of available tools for OpenAI function calling"""
        return {
            'add': self,
            'subtract': self,
            'multiply': self,
            'divide': self,
            'power': self,
            'square_root': self,
            'percentage': self,
        }
