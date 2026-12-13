def f_to_c(f: float) -> float:
    """Convert degrees Fahrenheit to degrees Celsius.

    >>> f_to_c(32)
    0.0
    >>> f_to_c(212)
    100.0
    >>> f_to_c(-40)
    -40.0
    """
    return (f - 32) * 5 / 9
