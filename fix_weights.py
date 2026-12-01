"""Minimal Shopify Variant Grams converter for supplier CSVs."""


def to_shopify_grams(value: float, unit: str) -> int:
    factors = {
        "g": 1.0,
        "kg": 1000.0,
        "lb": 453.59237,
        "lbs": 453.59237,
        "oz": 28.349523,
    }
    key = unit.strip().lower()
    if key not in factors:
        raise ValueError(f"Unsupported weight unit: {unit}")
    return round(value * factors[key])


if __name__ == "__main__":
    for val, u in [(2.5, "lbs"), (12, "oz"), (1.2, "kg")]:
        print(f"{val} {u} -> {to_shopify_grams(val, u)} g")
