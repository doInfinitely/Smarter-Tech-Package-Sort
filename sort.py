def sort(width, height, length, mass):
    """Dispatch a package to the correct stack based on its dimensions and mass.

    Args:
        width: Package width in centimeters.
        height: Package height in centimeters.
        length: Package length in centimeters.
        mass: Package mass in kilograms.

    Returns:
        A string: "STANDARD", "SPECIAL", or "REJECTED".
    """
    bulky = (width * height * length >= 1_000_000
             or width >= 150
             or height >= 150
             or length >= 150)

    heavy = mass >= 20

    if bulky and heavy:
        return "REJECTED"
    if bulky or heavy:
        return "SPECIAL"
    return "STANDARD"
