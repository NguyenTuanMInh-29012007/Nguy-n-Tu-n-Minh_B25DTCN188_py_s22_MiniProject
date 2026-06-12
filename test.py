import pytest
from MnProject import calculate_energy_financials


@pytest.mark.parametrize(
    "old_idx, new_idx, expected_kwh, expected_discount, expected_price",
    [
        (0, 49999, 49999, 0, 49999 * 3000 * 1.0),
        (0, 50000, 50000, 3, 50000 * 3000 * 0.97),
        (0, 50001, 50001, 3, 50001 * 3000 * 0.97),
        (2000, 2000, 0, 0, 0.0),
    ],
    ids=[
        "under_boundary_49999kwh",
        "exact_boundary_50000kwh",
        "above_boundary_50001kwh",
        "zero_consumption_edge",
    ],
)
def test_calculate_energy_financials_boundary_cases(
    old_idx, new_idx, expected_kwh, expected_discount, expected_price
):
    mock_devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": old_idx,
            "new_index": new_idx,
            "status": "Normal",
        }
    ]

    total_kwh, discount_rate, final_cost = calculate_energy_financials(
        mock_devices
    )

    assert total_kwh == expected_kwh
    assert discount_rate == expected_discount
    assert final_cost == pytest.approx(expected_price)


def test_calculate_energy_financials_empty_system():
    total_kwh, discount_rate, final_cost = calculate_energy_financials([])
    assert (total_kwh, discount_rate, final_cost) == (0, 0, 0.0)