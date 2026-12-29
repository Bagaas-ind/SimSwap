import pytest

from simswaplab.models import Subscriber


@pytest.mark.parametrize(
    "field_values",
    [
        (None, "User", "+00000000001", "SIM-A", False),
        ("SUB-1", 42, "+00000000001", "SIM-A", False),
        ("SUB-1", "User", "+00000000001", None, False),
        ("SUB-1", "User", "+00000000001", "SIM-A", 1),
    ],
)
def test_subscriber_rejects_invalid_field_types(field_values: tuple) -> None:
    with pytest.raises(ValueError):
        Subscriber(*field_values)
