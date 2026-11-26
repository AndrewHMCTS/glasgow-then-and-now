import pytest

from ingest.date_parse import DateRange, parse_date


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("1963", DateRange(1963, 1963, "year")),
        ("1965-06", DateRange(1965, 1965, "year")),
        ("1961-10-06", DateRange(1961, 1961, "day")),
        ("1961-10-06 14:22:01", DateRange(1961, 1961, "day")),
        ("c.1910", DateRange(1905, 1915, "circa")),
        ("circa 1880", DateRange(1875, 1885, "circa")),
        ("1950s", DateRange(1950, 1959, "decade")),
        ("1901-1905", DateRange(1901, 1905, "range")),
        ("1901–05", DateRange(1901, 1905, "range")),
        ("c.1460-1870", DateRange(1460, 1870, "range")),
        ("19th century", DateRange(1801, 1900, "century")),
        ("12th century-1792", DateRange(1101, 1792, "range")),
        ("17 September 2024 (according to <span>Exif</span> data)", DateRange(2024, 2024, "year")),
        ("between 1868 and 1877<div>1868-1877</div>", DateRange(1868, 1877, "range")),
        ("Taken on 3 May 1971", DateRange(1971, 1971, "year")),
    ],
)
def test_parse_date(raw: str, expected: DateRange) -> None:
    assert parse_date(raw) == expected


@pytest.mark.parametrize("raw", [None, "", "unknown", "<span></span>"])
def test_parse_date_unparseable(raw: str | None) -> None:
    assert parse_date(raw) is None
