def c_to_k(c: float) -> float:
    """Convert degrees Celsius to kelvin.

    >>> c_to_k(0)
    273.15
    >>> c_to_k(100)
    373.15
    >>> c_to_k(-273.15)
    0.0
    """
    return c + 273.15
