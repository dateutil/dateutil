import pytest

from dateutil.parser import isoparse, isoparser


@pytest.mark.parametrize(
    "timestamp",
    [
        "2024-01-17T15:21:00-0800",
        "2024-01-17T152100-08:00",
        "20240117T15:21:00-08:00",
        "2024-01-17T152100-0800",
        "20240117T15:21:00-0800",
        "20240117T152100-08:00",
    ],
)
def test_mixed_separators_require_opt_in_to_reject(timestamp):
    assert isoparser(sep="T").isoparse(timestamp) == isoparse(timestamp)
    with pytest.raises(ValueError, match="Inconsistent use of separators"):
        isoparser(strict_separators=True).isoparse(timestamp)


@pytest.mark.parametrize(
    "timestamp",
    [
        "20240117T152100-0800",
        "2024-01-17T15:21:00-08:00",
        "2024-01-17T15Z",
        "2024-01-17T15:21-08",
        "20240117T1521Z",
        "2024-01-17",
        "2024-01-17T24:00Z",
    ],
)
def test_consistent_separators_in_strict_mode(timestamp):
    assert isoparser(strict_separators=True).isoparse(timestamp) == isoparse(
        timestamp
    )


def test_existing_parser_instance_without_strict_separator_state():
    parser = isoparser(sep="T")
    del parser._strict_separators
    timestamp = "2024-01-17T15:21:00-0800"
    assert parser.isoparse(timestamp) == isoparse(timestamp)
