#!/usr/bin/env python3
"""Find niche businesses in a city that have no website but do have contact details.

Usage: python find_leads.py <niche> <city>
Output: JSON array of {name, niche, city, address, phone, email, social, hours}.
"""

import json
import sys
import urllib.parse
import urllib.request

API_URL = "https://overpass-api.de/api/interpreter"
WEBSITE_TAGS = ("website", "contact:website")
PHONE_TAGS = ("phone", "contact:phone", "telephone")
EMAIL_TAGS = ("email", "contact:email")
SOCIAL_TAGS = (
    "contact:facebook", "facebook",
    "contact:instagram", "instagram",
    "contact:twitter", "twitter",
    "contact:linkedin", "linkedin",
    "contact:youtube", "youtube",
)


def _escape(value):
    """Escape quotes and backslashes for an Overpass regex literal."""
    return str(value).replace("\\", "\\\\").replace('"', '\\"')


def build_query(niche, city):
    """Build an Overpass query for a niche near a city (city kept in a comment)."""
    term = _escape(niche)
    area = _escape(city.split(",")[0].strip())
    return (
        "[out:json][timeout:60];\n"
        f"// city: {_escape(city)}\n"
        f'area["name"~"^{area}$",i]->.area;\n'
        "(\n"
        f'  nwr["name"~"{term}",i](area.area);\n'
        f'  nwr["amenity"~"{term}",i](area.area);'
        f' nwr["shop"~"{term}",i](area.area);\n'
        f'  nwr["healthcare"~"{term}",i](area.area);'
        f' nwr["office"~"{term}",i](area.area);\n'
        ");\n"
        "out tags center;"
    )


def fetch(query, opener=None, timeout=60):
    """POST the query to Overpass and return the decoded JSON payload."""
    if opener is None:
        opener = urllib.request.urlopen
    data = urllib.parse.urlencode({"data": query}).encode("utf-8")
    response = opener(API_URL, data=data, timeout=timeout)
    try:
        return json.loads(response.read().decode("utf-8"))
    finally:
        close = getattr(response, "close", None)
        if close is not None:
            close()


def _first(tags, keys):
    for key in keys:
        value = tags.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return ""


def _address(tags, element):
    line = " ".join(part for part in (
        _first(tags, ("addr:housenumber",)), _first(tags, ("addr:street",))
    ) if part)
    locality = ", ".join(part for part in (
        _first(tags, ("addr:city",)), _first(tags, ("addr:postcode",))
    ) if part)
    address = ", ".join(part for part in (line, locality) if part)
    if address:
        return address
    center = element.get("center") or {}
    lat = center.get("lat", element.get("lat"))
    lon = center.get("lon", element.get("lon"))
    if lat is not None and lon is not None:
        return f"{lat}, {lon}"
    return ""


def parse_elements(elements, niche, city):
    """Keep only entries with contact details and no website tag."""
    leads = []
    for element in elements or []:
        tags = element.get("tags") or {}
        if any(tags.get(key) for key in WEBSITE_TAGS):
            continue
        phone = _first(tags, PHONE_TAGS)
        email = _first(tags, EMAIL_TAGS)
        social = "; ".join(
            f"{key.split(':')[-1]}: {tags[key]}"
            for key in SOCIAL_TAGS
            if isinstance(tags.get(key), str) and tags[key].strip()
        )
        if not (phone or email or social):
            continue
        leads.append({
            "name": _first(tags, ("name",)),
            "niche": niche,
            "city": city,
            "address": _address(tags, element),
            "phone": phone,
            "email": email,
            "social": social,
            "hours": _first(tags, ("opening_hours",)),
        })
    return leads


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) != 2:
        print("Usage: find_leads.py <niche> <city>", file=sys.stderr)
        return 2
    niche, city = args
    try:
        payload = fetch(build_query(niche, city))
    except (OSError, ValueError) as exc:
        print(f"Overpass request failed: {exc}", file=sys.stderr)
        return 1
    leads = parse_elements(payload.get("elements", []), niche, city)
    json.dump(leads, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
