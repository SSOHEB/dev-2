from packmeasure import carton_count


def quote_freight(units: int, capacity: int) -> dict:
    cartons = carton_count(units, capacity)
    return {"currency": "USD", "freight_cents": 725 * cartons}

if __name__ == "__main__":
    import argparse
    import json

    parser = argparse.ArgumentParser(description="Freight billing")
    parser.add_argument("units", type=int)
    parser.add_argument("--capacity", type=int, default=12)
    args = parser.parse_args()
    print(json.dumps(quote_freight(args.units, args.capacity)))
