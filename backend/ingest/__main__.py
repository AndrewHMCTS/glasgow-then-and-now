import argparse
import sys

from sqlalchemy.orm import Session

from app.db import get_engine
from ingest.base import upsert
from ingest.sources import SOURCES


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m ingest", description="Ingest a photo source")
    parser.add_argument("source", choices=sorted(SOURCES))
    parser.add_argument("--city", default="glasgow")
    parser.add_argument("--decades", help="comma-separated, e.g. 1950,1960 (wikimedia only)")
    parser.add_argument("--max-per-decade", type=int, default=500)
    args = parser.parse_args(argv)

    if args.source == "wikimedia_commons":
        decades = [int(d) for d in args.decades.split(",")] if args.decades else None
        source = SOURCES[args.source](  # type: ignore[call-arg]
            city=args.city, decades=decades, max_per_decade=args.max_per_decade
        )
    else:
        source = SOURCES[args.source]()

    with Session(get_engine()) as session:
        n = upsert(session, source.records())
    print(f"{args.source}: upserted {n} records")
    return 0


if __name__ == "__main__":
    sys.exit(main())
