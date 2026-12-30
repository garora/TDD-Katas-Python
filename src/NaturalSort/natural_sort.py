"""Natural Order String Sorting kata."""

import re
from collections.abc import Sequence
from unicodedata import decimal


def natural_sort_key(value):
    """Compare text case-sensitively and decimal runs by numeric value."""
    if not isinstance(value, str):
        raise TypeError("value must be a string")

    # A capturing split always puts text at even positions and digits at odd
    # positions, including when a string starts or ends with a number.
    parts = re.split(r"(\d+)", value)
    for index in range(1, len(parts), 2):
        digits = "".join(str(decimal(char)) for char in parts[index])
        significant = digits.lstrip("0") or "0"
        # Compare lengths before digits, without converting long runs to int.
        parts[index] = (len(significant), significant)
    return tuple(parts)


def natural_sort(values):
    """Return a new list, keeping the input order when keys compare equal."""
    if not isinstance(values, Sequence) or isinstance(values, (str, bytes, bytearray)):
        raise TypeError("values must be a sequence of strings")
    return sorted(values, key=natural_sort_key)
