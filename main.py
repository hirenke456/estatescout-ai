import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def assessment_gap_percent(
    asking_price: int,
    assessed_value: int
) -> float:

    if asking_price <= 0 or assessed_value <= 0:
        raise ValueError(
            "Prices and assessments must be greater than zero."
        )

    return (
        (assessed_value - asking_price)
        / assessed_value
        * 100
    )

def calculate_gross_rental_yield(
    purchase_price: int,
    monthly_rent: float
) -> float:

    if purchase_price <= 0:
        raise ValueError("Purchase price must be greater than zero.")

    if monthly_rent < 0:
        raise ValueError("Monthly rent cannot be negative.")

    return (monthly_rent * 12 * 100) / purchase_price

def main() -> None:

    path = BASE_DIR / "data" / "sample_property.json"

    property_data = json.loads(
        path.read_text(encoding="utf-8")
    )

    price = property_data["asking_price"]
    assessment = property_data["assessed_value"]

    gap = assessment_gap_percent(price, assessment)
    rental_yield = calculate_gross_rental_yield(price, property_data["monthly_rent"])
    print("EstateScout AI | Sample property report")
    print(f"City: {property_data['city']}")
    print(f"Asking price: CAD ${price:,}")
    print(f"Municipal assessment: CAD ${assessment:,}")
    print(f"Assessment gap: {gap:.2f}%")
    print(f"Gross rental yield: {rental_yield:.2f}%")   


if __name__ == "__main__":
    main()