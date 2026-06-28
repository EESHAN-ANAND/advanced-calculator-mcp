"""Advanced Calculator MCP server (served over streamable HTTP).

Unlike the basic `calculator` server (which runs over stdio and is launched by
the host), this one runs as a standalone HTTP service. You start it yourself;
clients connect to it at  http://127.0.0.1:8000/mcp.

Tools: the four basics plus power, sqrt, absolute, logarithm, log10,
factorial, modulo, nth_root, exp, gcd, lcm, and trig (sin/cos/tan).
"""

import math

from fastmcp import FastMCP

# FastMCP Cloud discovers this `mcp` object and serves it itself.
# For LOCAL runs, host/port are passed to mcp.run() at the bottom.
mcp = FastMCP("advanced-calculator")


# --- Basic arithmetic ------------------------------------------------------
@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a."""
    return a - b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# --- Advanced operations ---------------------------------------------------
@mcp.tool()
def power(base: float, exponent: float) -> float:
    """Raise base to the power of exponent (base ** exponent)."""
    return math.pow(base, exponent)


@mcp.tool()
def sqrt(x: float) -> float:
    """Square root of x (x must be >= 0)."""
    if x < 0:
        raise ValueError("Cannot take the square root of a negative number")
    return math.sqrt(x)


@mcp.tool()
def nth_root(x: float, n: float) -> float:
    """The n-th root of x. For even roots, x must be >= 0."""
    if n == 0:
        raise ValueError("Root degree n cannot be zero")
    if x < 0 and (round(n) == n) and (int(n) % 2 == 0):
        raise ValueError("Cannot take an even root of a negative number")
    # Preserve sign for odd roots of negative numbers.
    if x < 0:
        return -math.pow(-x, 1.0 / n)
    return math.pow(x, 1.0 / n)


@mcp.tool()
def absolute(x: float) -> float:
    """Absolute value of x."""
    return abs(x)


@mcp.tool()
def logarithm(x: float, base: float = math.e) -> float:
    """Logarithm of x to the given base (default: natural log, base e). x must be > 0."""
    if x <= 0:
        raise ValueError("Logarithm is only defined for positive numbers")
    if base <= 0 or base == 1:
        raise ValueError("Log base must be positive and not equal to 1")
    return math.log(x, base)


@mcp.tool()
def log10(x: float) -> float:
    """Base-10 logarithm of x (x must be > 0)."""
    if x <= 0:
        raise ValueError("Logarithm is only defined for positive numbers")
    return math.log10(x)


@mcp.tool()
def exp(x: float) -> float:
    """e raised to the power of x."""
    return math.exp(x)


@mcp.tool()
def factorial(n: int) -> int:
    """Factorial of a non-negative integer n."""
    if n < 0:
        raise ValueError("Factorial is only defined for non-negative integers")
    if int(n) != n:
        raise ValueError("Factorial is only defined for integers")
    return math.factorial(int(n))


@mcp.tool()
def modulo(a: float, b: float) -> float:
    """Remainder of a divided by b (a % b)."""
    if b == 0:
        raise ValueError("Cannot take modulo by zero")
    return a % b


@mcp.tool()
def gcd(a: int, b: int) -> int:
    """Greatest common divisor of two integers."""
    return math.gcd(int(a), int(b))


@mcp.tool()
def lcm(a: int, b: int) -> int:
    """Least common multiple of two integers."""
    return math.lcm(int(a), int(b))


@mcp.tool()
def sin(x: float, degrees: bool = False) -> float:
    """Sine of x. Set degrees=true to pass x in degrees (default radians)."""
    return math.sin(math.radians(x) if degrees else x)


@mcp.tool()
def cos(x: float, degrees: bool = False) -> float:
    """Cosine of x. Set degrees=true to pass x in degrees (default radians)."""
    return math.cos(math.radians(x) if degrees else x)


@mcp.tool()
def tan(x: float, degrees: bool = False) -> float:
    """Tangent of x. Set degrees=true to pass x in degrees (default radians)."""
    return math.tan(math.radians(x) if degrees else x)


if __name__ == "__main__":
    # Local run only. On FastMCP Cloud this block is NOT executed — the platform
    # imports the `mcp` object above and serves it with its own HTTP transport.
    mcp.run(transport="http", host="127.0.0.1", port=8000)
