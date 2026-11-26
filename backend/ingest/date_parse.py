"""Turn the messy free-text dates found on archive records into a year range.

Examples:
    "1963"                -> (1963, 1963, "year")
    "1965-06" / "1961-10-06" -> year precision
    "c.1910" / "circa 1910" -> (1905, 1915, "circa")
    "1950s"               -> (1950, 1959, "decade")
    "1901-1905" / "1901–05" -> (1901, 1905, "range")
    "between 1868 and 1877" -> (1868, 1877, "range")
    "19th century"        -> (1801, 1900, "century")
    "12th century-1792"   -> (1101, 1792, "range")
"""

import html
import re
from dataclasses import dataclass

Precision = str  # "day" | "year" | "circa" | "decade" | "range" | "century"


@dataclass(frozen=True)
class DateRange:
    start: int
    end: int
    precision: Precision


_TAGS = re.compile(r"<[^>]+>")
_CENTURY = re.compile(r"(\d{1,2})(?:st|nd|rd|th)\s+century", re.I)
_CIRCA = re.compile(r"\b(?:c\.?|ca\.?|circa)\s*(\d{4})\b", re.I)
_DECADE = re.compile(r"\b(\d{3})0s\b")
_RANGE = re.compile(r"\b(\d{4})\s*[-–—/]\s*(\d{2,4})\b(?!-\d)")
_BETWEEN = re.compile(r"\bbetween\s+(\d{4})\s+and\s+(\d{4})\b", re.I)
_ISO = re.compile(r"\b(\d{4})-(\d{2})(?:-(\d{2}))?\b")
_YEAR = re.compile(r"\b(1[0-9]{3}|20[0-9]{2})\b")


def _century(n: int) -> tuple[int, int]:
    return (n - 1) * 100 + 1, n * 100


def _clean(text: str) -> str:
    text = html.unescape(_TAGS.sub(" ", text))
    # Drop "(according to Exif data)" style notes and ISO times.
    text = re.sub(r"\(.*?\)", " ", text)
    text = re.sub(r"\d{2}:\d{2}(:\d{2})?", " ", text)
    return " ".join(text.split())


def parse_date(raw: str | None) -> DateRange | None:
    if not raw:
        return None
    text = _clean(raw)
    if not text:
        return None

    # Century, possibly as the start of a range: "12th century-1792".
    m = _CENTURY.search(text)
    if m:
        start, end = _century(int(m.group(1)))
        tail = _YEAR.search(text[m.end() :])
        if tail:
            return DateRange(start, int(tail.group(1)), "range")
        return DateRange(start, end, "century")

    # Commons' {{other date|between|...}} renders as "between 1868 and 1877".
    m = _BETWEEN.search(text)
    if m and int(m.group(1)) <= int(m.group(2)):
        return DateRange(int(m.group(1)), int(m.group(2)), "range")

    m = _ISO.search(text)
    if m and 1 <= int(m.group(2)) <= 12:
        return DateRange(int(m.group(1)), int(m.group(1)), "day" if m.group(3) else "year")

    m = _RANGE.search(text)
    if m:
        a, b = m.group(1), m.group(2)
        start = int(a)
        end = int(a[: 4 - len(b)] + b) if len(b) < 4 else int(b)
        if start <= end:
            return DateRange(start, end, "range")

    m = _CIRCA.search(text)
    if m:
        y = int(m.group(1))
        return DateRange(y - 5, y + 5, "circa")

    m = _DECADE.search(text)
    if m:
        start = int(m.group(1)) * 10
        return DateRange(start, start + 9, "decade")

    m = _YEAR.search(text)
    if m:
        y = int(m.group(1))
        return DateRange(y, y, "year")
    return None
