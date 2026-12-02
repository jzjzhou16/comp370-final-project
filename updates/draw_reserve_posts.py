#!/usr/bin/env python3
"""Draw reserve posts to replace annotated posts that turn out to be irrelevant.

Usage (from project root, after build_movie_dataset.py has been run):
    python3 scripts/draw_reserve_posts.py              # 150 reserve posts
    python3 scripts/draw_reserve_posts.py --n 200

What it does
  * Rebuilds the focal film's sample-eligible pool with exactly the same cleaning,
    relevance rule and 10-word minimum as build_movie_dataset.py (it imports them).
  * Removes every post already in data/processed/final_500_posts.tsv.
  * Draws N posts uniformly at random with a separate fixed seed, in a random order,
    and writes data/processed/reserve_posts.tsv (IDs R001, R002, ...).

How to use the reserve
  * Each time a post in the 500 is marked relevance_check = N, code the next reserve
    post IN ORDER (R001, then R002, ...) until the number of relevant posts reaches 500.
  * Never skip a reserve post or pick by hand; that keeps the sample random.
  * Report how many replacements were needed.

Does not change final_500_posts.tsv, open_coding_200.tsv or sampling_summary.json.
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_movie_dataset import MOVIES, PROJECT_ROOT, build_pool, sample_eligible, write_tsv  # noqa: E402

RESERVE_SEED = 3702027  # different from the main sampling seed (3702026)
FIELDS = ["post_id", "movie", "date_utc", "post_text", "post_url",
          "uri", "filter_reason", "relevance_check", "topic_code"]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--n", type=int, default=150, help="Number of reserve posts to draw (default 150)")
    parser.add_argument("--raw-dir", type=Path, default=PROJECT_ROOT / "data/raw/bluesky_release_week_v2")
    parser.add_argument("--processed-dir", type=Path, default=PROJECT_ROOT / "data/processed")
    parser.add_argument("--seed", type=int, default=RESERVE_SEED)
    args = parser.parse_args()

    focal = [slug for slug, cfg in MOVIES.items() if cfg["n"] > 0]
    if len(focal) != 1:
        raise SystemExit(f"Expected exactly one film with sample_posts > 0, found {focal}")
    slug = focal[0]

    sample_path = args.processed_dir / "final_500_posts.tsv"
    with sample_path.open(encoding="utf-8-sig", newline="") as f:
        already = {row["uri"] for row in csv.DictReader(f, delimiter="\t")}

    posts = json.loads((args.raw_dir / f"{slug}.json").read_text(encoding="utf-8"))
    _, qualified = build_pool(slug, posts)
    pool = [row for row in sample_eligible(qualified) if row["uri"] not in already]
    if len(pool) < args.n:
        raise SystemExit(f"Only {len(pool)} unused eligible posts, {args.n} requested.")

    reserve = random.Random(args.seed).sample(pool, args.n)  # random order = order of use
    rows = [{**row, "post_id": f"R{i:03d}", "relevance_check": "", "topic_code": ""}
            for i, row in enumerate(reserve, start=1)]
    out = args.processed_dir / "reserve_posts.tsv"
    write_tsv(out, FIELDS, rows)
    print(f"{MOVIES[slug]['name']}: {len(pool):,} unused eligible posts; drew {args.n} reserve posts "
          f"(seed {args.seed}) -> {out}")
    print("Use them in order (R001, R002, ...) to replace posts marked relevance_check = N.")


if __name__ == "__main__":
    main()
