import pytest

from billing import quote_freight


@pytest.mark.parametrize(("units", "expected"), [(0, 0), (12, 725), (24, 1450), (25, 2175)])
def test_split_shipment(units, expected):
    result = quote_freight(units, 12)
    assert result["freight_cents"] == expected


@pytest.mark.parametrize(("units", "capacity"), [(-1, 12), (3, 0)])
def test_invalid_dimensions(units, capacity):
    with pytest.raises(ValueError):
        quote_freight(units, capacity)
