"""Listing Rescue for Small Hosts, berkahmuse.

One short first-week plan: an agent finds weak small-host listings,
rewrites one free as a demo, and sells a five-listing rescue pack
paid upfront, with the arithmetic and a buffer shown.
"""

import os

PLAN = (
    "Listing Rescue: sell listing rewrites to small Airbnb hosts/property agents. "
    "Today, agent scans one city's public listings, picks 80 with weak "
    "titles/photos/descriptions, and rewrites 1 free as demo: title, description, "
    "photo captions, guest FAQ. Offer: 5 listings for $99, paid upfront by payment "
    "link, delivered 24-48h; agent drafts, you verify facts/prices. Math: 80 "
    "outreach -> 25 open demo -> 12 serious chats -> 11 packages x $99=$1,089; "
    "after ~3% fee ~$1,056. Start cost $0: public pages, laptop, payment link, "
    "no ads. Day1: list + 10 demos. Days2-4: send 80, follow up twice. Days3-6: "
    "deliver batches, 1 revision each. Day7: referrals + upsell. Buffer: if only "
    "9 sell ($891), add 3 review-reply packs x $59=$177; $1,068 gross before fees."
)


def check_gate(text):
    """UTF-8 plan inside the 1-900 character gate, no blank edges.

    Also require the headline arithmetic and the Day7 close, so a
    truncated edit cannot silently ship a plan without its proof.
    """
    if not 1 <= len(text) <= 900:
        return False
    if text != text.strip() or not text.strip():
        return False
    return "$1,089" in text and "Day7" in text


def main():
    assert check_gate(PLAN), len(PLAN)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PLAN)


if __name__ == "__main__":
    main()
