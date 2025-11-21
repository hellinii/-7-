"""
Public API for the simplecalc package.
"""

from .operations import add, divide, multiply, power, subtract
from .calculator import Calculator

__all__ = [
    "Calculator",
    "add",
    "subtract",
    "multiply",
    "divide",
    "power",
]
