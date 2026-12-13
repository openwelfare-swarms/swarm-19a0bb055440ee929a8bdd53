def c_to_f(c: float) -> float:
    """Convert degrees Celsius to degrees Fahrenheit.

    >>> c_to_f(0)
    32.0
    >>> c_to_f(100)
    212.0
    >>> c_to_f(-40)
    -40.0
    """
    return c * 9 / 5 + 32
