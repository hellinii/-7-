"""
Safe arithmetic expression evaluator built on top of Python's AST.
"""

import ast
from typing import Callable, Dict, Union

from .operations import add, divide, multiply, power, subtract

Number = Union[int, float]

BinOpFunc = Callable[[Number, Number], Number]
UnaryOpFunc = Callable[[Number], Number]


class Calculator:
    """Evaluate arithmetic expressions using a restricted AST whitelist."""

    _BIN_OPS: Dict[type, BinOpFunc] = {
        ast.Add: add,
        ast.Sub: subtract,
        ast.Mult: multiply,
        ast.Div: divide,
        ast.Pow: power,
    }
    _UNARY_OPS: Dict[type, UnaryOpFunc] = {
        ast.UAdd: lambda x: x,
        ast.USub: lambda x: -x,
    }

    def calculate(self, expression: str) -> float:
        """
        Evaluate an arithmetic expression made of numbers and +, -, *, /, **, parentheses.

        Args:
            expression: The expression string to evaluate.

        Raises:
            ValueError: If the expression is empty, invalid, or uses unsupported constructs.
        """
        if not expression or expression.strip() == "":
            raise ValueError("expression cannot be empty")

        try:
            parsed = ast.parse(expression, mode="eval")
        except SyntaxError as exc:
            raise ValueError(f"invalid expression: {exc}") from exc

        result = self._evaluate_node(parsed.body)
        return float(result)

    def _evaluate_node(self, node: ast.AST) -> Number:
        if isinstance(node, ast.BinOp):
            op_type = type(node.op)
            if op_type not in self._BIN_OPS:
                raise ValueError(f"unsupported operator: {op_type.__name__}")

            left = self._evaluate_node(node.left)
            right = self._evaluate_node(node.right)

            # division by zero check is handled explicitly for clearer errors
            if op_type is ast.Div and right == 0:
                raise ValueError("division by zero")

            return self._BIN_OPS[op_type](left, right)

        if isinstance(node, ast.UnaryOp):
            op_type = type(node.op)
            if op_type not in self._UNARY_OPS:
                raise ValueError(f"unsupported unary operator: {op_type.__name__}")
            return self._UNARY_OPS[op_type](self._evaluate_node(node.operand))

        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value
            raise ValueError(f"unsupported literal: {node.value!r}")

        if isinstance(node, ast.Expr):  # pragma: no cover - not expected in eval mode
            return self._evaluate_node(node.value)

        raise ValueError(f"unsupported expression element: {type(node).__name__}")
