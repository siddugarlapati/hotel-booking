"""Offline hotel-search link generator. It never accesses a booking service."""
import argparse
from datetime import date
from urllib.parse import quote

def build_search_link(location: str, check_in: str, check_out: str, adults: int = 2,
                      *, today: date | None = None) -> str:
    """Validate a request and return a URL in the original tutorial's format."""
    if not isinstance(location, str) or any(ord(c) < 32 or ord(c) == 127 for c in location):
        raise ValueError("location must be printable text")
    location = location.strip()
    if not location or len(location) > 150 or location in (".", ".."):
        raise ValueError("location must contain 1–150 characters")
    if type(adults) is not int or not 1 <= adults <= 10:
        raise ValueError("adults must be an integer between 1 and 10")
    try:
        start, end = date.fromisoformat(check_in), date.fromisoformat(check_out)
        if start.isoformat() != check_in or end.isoformat() != check_out:
            raise ValueError
    except (ValueError, TypeError):
        raise ValueError("dates must use YYYY-MM-DD") from None
    if start < (today if today is not None else date.today()):
        raise ValueError("check-in cannot be in the past")
    if end <= start:
        raise ValueError("check-out must be after check-in")
    location_path = quote(location, safe="")
    return f"https://www.kayak.co.in/hotels/{location_path}/{start.isoformat()}/{end.isoformat()}/{adults}adults"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("location")
    parser.add_argument("check_in")
    parser.add_argument("check_out")
    parser.add_argument("--adults", type=int, default=2)
    args = parser.parse_args()
    try:
        link = build_search_link(**vars(args))
    except ValueError as error:
        parser.error(str(error))
    print(link)
    print("Generated link only; not checked for availability, prices, or booking.")

if __name__ == "__main__":
    main()
