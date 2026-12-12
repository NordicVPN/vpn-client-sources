"""Verify a published source registry release using only the Python standard library."""

import csv
import hashlib
import json
import re
from collections import Counter
from datetime import datetime
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parent
FILES = {"data/sources.csv", "data/sources.json"}
FIELDS = (
    "app", "name", "platform", "channel", "variant", "identifier", "url",
    "publisher_source", "storefront", "http_status", "resolved_url", "observed_at_utc",
)
PLATFORMS = {"android", "android-tv", "ios", "linux", "macos", "tvos", "windows"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_manifest():
    lines = (ROOT / "SHA256SUMS").read_text(encoding="ascii").splitlines()
    entries = [line.split("  ", 1) for line in lines]
    require(len(entries) == len(FILES) and {path for _, path in entries} == FILES,
            "unexpected files in SHA256SUMS")
    for expected, path in entries:
        actual = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
        require(actual == expected, f"{path}: SHA-256 mismatch")


def https_url(value):
    url = urlsplit(value)
    require(url.scheme == "https" and url.hostname and url.username is None and url.password is None,
            f"invalid public HTTPS URL: {value}")
    return url


def validate_row(row):
    require(set(row) == set(FIELDS), "unexpected JSON fields")
    require(type(row["http_status"]) is int and 100 <= row["http_status"] <= 599,
            "invalid HTTP status")
    require(all(isinstance(row[field], str) for field in FIELDS if field != "http_status"),
            "invalid value type")
    require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", row["app"]) and row["name"].strip(),
            "invalid app identifier or name")
    require(row["platform"] in PLATFORMS, "invalid platform")
    require(re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", row["observed_at_utc"]),
            "expected UTC timestamp with seconds")
    datetime.fromisoformat(row["observed_at_utc"].replace("Z", "+00:00"))
    url = https_url(row["url"])
    https_url(row["publisher_source"])
    https_url(row["resolved_url"])

    identifier = row["identifier"]
    storefront = row["storefront"]
    channel = row["channel"]
    if channel == "app-store":
        match = re.fullmatch(r"/(?:([a-z]{2})/)?app/[^/]+/id([0-9]+)", url.path)
        require(url.hostname == "apps.apple.com" and match, "invalid App Store address")
        country, app_id = match.groups()
        require(app_id == identifier and (country or "").upper() == storefront,
                "App Store ID or storefront differs from URL")
    elif channel == "google-play":
        require(url.hostname == "play.google.com" and url.path == "/store/apps/details"
                and parse_qs(url.query).get("id") == [identifier]
                and re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_]*(?:\.[a-zA-Z0-9_]+)+", identifier),
                "invalid Google Play address or package ID")
    elif channel == "github-releases":
        require(url.hostname == "github.com" and url.path == f"/{identifier}/releases"
                and re.fullmatch(r"[\w.-]+/[\w.-]+", identifier),
                "invalid GitHub Releases address or repository")
    elif channel == "publisher-site":
        require(not identifier and row["url"] == row["publisher_source"], "invalid publisher site")
    else:
        raise ValueError(f"unknown channel: {channel}")
    require(channel == "app-store" or not storefront, "storefront is only recorded for App Store")


def main():
    verify_manifest()
    source = json.loads((ROOT / "data/sources.json").read_text(encoding="utf-8"))
    require(isinstance(source, list) and source, "expected a nonempty JSON array")
    with (ROOT / "data/sources.csv").open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        require(tuple(reader.fieldnames or ()) == FIELDS, "unexpected CSV header")
        csv_rows = list(reader)
    keys = set()
    observations = {}
    for number, row in enumerate(source, start=1):
        try:
            validate_row(row)
            key = tuple(row[field] for field in ("app", "platform", "channel", "url"))
            require(key not in keys, "duplicate app/platform/channel/URL")
            keys.add(key)
            status = tuple(row[field] for field in ("http_status", "resolved_url", "observed_at_utc"))
            require(observations.setdefault(row["url"], status) == status, "conflicting observations for URL")
        except (TypeError, ValueError) as error:
            raise ValueError(f"row {number}: {error}") from error
    string_rows = [{field: str(row[field]) for field in FIELDS} for row in source]
    require(csv_rows == string_rows, "CSV and JSON rows differ")
    counts = Counter(status[0] for status in observations.values())
    summary = ", ".join(f"{status}: {count}" for status, count in sorted(counts.items()))
    print(f"OK: {len({row['app'] for row in source})} apps, {len(source)} rows, "
          f"{len(observations)} URLs, HTTP {summary}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error
