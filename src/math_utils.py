"""Simple math utilities."""


def clamp(value: int, minimum: int, maximum: int) -> int:
    """Clamp value into the inclusive [minimum, maximum] range."""
    if minimum > maximum:
        raise ValueError("minimum cannot be greater than maximum")

    return max(minimum, min(value, maximum))
