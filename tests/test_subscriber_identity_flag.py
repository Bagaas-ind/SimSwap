import pytest

from simswaplab.models import Subscriber


@pytest.mark.parametrize("value", [0, 1, "true", None, []])
def test_identity_verified_must_be_boolean(value: object) -> None:
    with pytest.raises(ValueError, match="boolean"):
        Subscriber("SUB-1", "Synthetic User", "+00000000001", "SIM-A", value)
