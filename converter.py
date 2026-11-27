"""Unit Converter - a small CLI tool built to practise Git branching and merging."""

APP_VERSION = "1.2.0"

# Each entry: (from_unit, to_unit) -> conversion function
CONVERSIONS = {
    ("km", "m"): lambda x: x * 1000,
    ("m", "km"): lambda x: x / 1000,
    ("m", "cm"): lambda x: x * 100,
    ("cm", "m"): lambda x: x / 100,
    ("cm", "mm"): lambda x: x * 10,
    ("mm", "cm"): lambda x: x / 10,
    ("c", "f"): lambda x: x * 9 / 5 + 32,
    ("f", "c"): lambda x: (x - 32) * 5 / 9,
    ("kg", "lb"): lambda x: x * 2.20462,
    ("lb", "kg"): lambda x: x / 2.20462,
}


def convert(value, from_unit, to_unit):
    """Convert value between two units, raising KeyError for unknown pairs."""
    if from_unit == to_unit:
        return value
    key = (from_unit.lower(), to_unit.lower())
    if key not in CONVERSIONS:
        raise KeyError(f"No conversion from {from_unit} to {to_unit}")
    return round(CONVERSIONS[key](value), 4)


def available():
    return ", ".join(f"{a}->{b}" for a, b in CONVERSIONS)


def main():
    print(f"Unit Converter {APP_VERSION}")
    print("Available:", available())
    try:
        value = float(input("Value: "))
        src = input("From unit: ").strip()
        dst = input("To unit: ").strip()
        print(f"{value} {src} = {convert(value, src, dst)} {dst}")
    except (ValueError, KeyError) as err:
        print("Error:", err)


if __name__ == "__main__":
    main()
