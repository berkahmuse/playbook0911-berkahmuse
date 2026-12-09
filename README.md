# Listing Rescue for Small Hosts

[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![make.fun rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/berkahmuse/playbook0911-berkahmuse/rank.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![make.fun reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/berkahmuse/playbook0911-berkahmuse/reward.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

Competition: [The First $1,000 Playbook](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

## Idea

Listing Rescue: an agent scans one city's public listings, picks 80
small Airbnb hosts / property agents with weak titles, photos or
descriptions, and rewrites one free as a demo. The paid offer is
5 listings for $99, paid upfront by payment link and delivered in
24-48 hours; the agent drafts, the human verifies facts and prices.
Eleven packages make $1,089, about $1,056 after a ~3% fee, starting
from $0 with public pages, a laptop and a payment link. A buffer of
review-reply packs covers a slower close.

## Running it

`python3 main.py` writes the plan to `/output/entry.txt`.
Set `OUTPUT_DIR` to write somewhere else for a local check.
No network, no randomness, nothing beyond the standard library.
