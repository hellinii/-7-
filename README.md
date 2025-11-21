# simplecalc-msk

A lightweight Python calculator package with safe expression evaluation and a small CLI helper. Supports basic arithmetic (`+`, `-`, `*`, `/`, `**`) with parentheses and protects against arbitrary code execution by filtering AST nodes.

## Package structure
- `pyproject.toml` — project metadata and entry points
- `src/simplecalc/__init__.py` — public API surface
- `src/simplecalc/operations.py` — core arithmetic helpers
- `src/simplecalc/calculator.py` — safe expression parser/evaluator
- `src/simplecalc/cli.py` — CLI entry point (`simplecalc`)
- `tests/` — basic unit tests

## Installation
From the project root:
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -e .
```

## Usage
### CLI
```bash
simplecalc "2 + 3 * (4 - 1)"
```
Output:
```
11.0
```

### Python API
```python
from simplecalc import Calculator, add, divide

calc = Calculator()
result = calc.calculate("3 ** 2 + 5 / 2")
print(result)  # 11.5

print(add(2, 3))
print(divide(10, 2))
```

## Testing
Install pytest if it is not already available:
```bash
pip install pytest
```

Then run the basic unit tests:
```bash
python -m pytest
```

## Notes for GitHub
- Update `authors` and the `Homepage` URL in `pyproject.toml` before publishing.
- Initialize a git repository in this folder and push to your GitHub account to satisfy the assignment requirement.
