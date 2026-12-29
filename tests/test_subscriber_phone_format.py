import pytest

from simswaplab.models import Subscriber


@pytest.mark.parametrize("phone", ["+000abcdefgh", "+00012345678x", "+628123456789", "00012345678"])
def test_subscriber_rejects_malformed_synthetic_phone_numbers(phone: str) -> None:
    with pytest.raises(ValueError, match="synthetic"):
        Subscriber("SUB-1", "Synthetic User", phone, "SIM-A")
