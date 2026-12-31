import pytest

from simswaplab.models import EventType, LabEvent


@pytest.mark.parametrize("details", ["", " ", None, 7])
def test_event_details_must_be_nonblank_text(details: object) -> None:
    with pytest.raises(ValueError, match="details"):
        LabEvent(EventType.OTP_ISSUED, "SUB-1", details)  # type: ignore[arg-type]
