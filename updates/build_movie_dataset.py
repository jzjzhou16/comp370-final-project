#!/usr/bin/env python3
"""Build a reproducible movie-discussion sample from full Bluesky JSON dumps (v2).

Usage (from project root):
    python3 scripts/build_movie_dataset.py

Inputs:
    data/raw/bluesky_release_week_v2/{movie_id}.json   (written by collect_release_week.py)
Outputs:
    data/processed/final_500_posts.tsv
    data/processed/open_coding_200.tsv
    data/processed/sampling_summary.json

What changed from v1 (search for "FIX" in the code):
  FIX 1  Every film uses the same relevance logic: the film is named, plus a cue specific
         to the 2026 release (or an unambiguous full title). Pure opinion words no longer
         count as evidence. Paired with the same-kind searches in movie_data.json.
  FIX 2  The feed-attribution / link-only screen now runs on the WHOLE pool before anything
         is counted (v1 only screened the 500), so coverage counts exclude those posts.
         The feed regex no longer requires a colon after "Published on".
  FIX 3  Posts with 10 or fewer whitespace-delimited words are excluded from the
         annotation SAMPLE only (too short to code). They still count toward coverage,
         because short posts can be about the film, and dropping them removed a different
         share of each film's posts (23% Spider-Man, 18% Odyssey, 14% Moana). The summary
         also reports coverage without short posts, as a robustness check.
Not changed on purpose (documented as limitations instead): link-preview-only matches,
duplicate texts from different post IDs, posts mis-tagged as English. TSV columns are
the same as v1.

Film quotas are for topic annotation, NOT estimates of Bluesky visibility.
Coverage = "rule_qualified_posts" in sampling_summary.json.
Uses only the Python standard library.
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import re
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

SEED = 3702026
PROJECT_ROOT = Path(__file__).resolve().parent.parent
MOVIE_DATA_PATH = PROJECT_ROOT / "data" / "movie_data.json"
with MOVIE_DATA_PATH.open(encoding="utf-8") as file:
    MOVIE_DATA = json.load(file)["movies"]
MOVIES = {
    movie["movie_id"]: {
        "name": movie["movie_name"],
        "start": movie["release_date"],
        "end": (date.fromisoformat(movie["release_date"]) + timedelta(days=7)).isoformat(),
        "n": movie["sample_posts"],
        "open_n": movie["open_coding_posts"],
        "queries": movie.get("search_queries") or [movie.get("search_query", "")],
    }
    for movie in MOVIE_DATA
}
TOTAL_SELECTED = sum(movie["n"] for movie in MOVIES.values())
TOTAL_OPEN_CODING = sum(movie["open_n"] for movie in MOVIES.values())
MIN_WORDS = 10


def rx(pattern: str, flags: int = 0) -> re.Pattern:
    return re.compile(pattern, re.IGNORECASE | flags)


# ---------------------------------------------------------------------------
# FIX 1: one relevance logic for every film.
#
# A post qualifies if it names the film (post text or link preview, as in v1) AND at least one of:
#   strong    an unambiguous full-title form (accepted on its own)
#   people    this film's own cast or crew
#   specific  terms that separate this film from the thing its name collides with
#             (Homer's poem / other Spider-Man media / the animated Moana films)
#   RELEASE_CUE shared: "saw / went to see / the new" + title, same for all films
#   THEATRICAL  shared cinema-release words, identical list for all three films
# A post that names a known *different* work ("exclude") is rejected unless it has
# a strong title or a cast/crew cue.
# Pure opinion words (great, bad, loved, hated...) are no longer evidence.
# ---------------------------------------------------------------------------
THEATRICAL = rx(
    r"\b(?:theat(?:er|re)s?|cinemas?|tickets?|box\s*office|opening\s+(?:weekend|day|night)|"
    r"screenings?|premiere|imax|70\s?mm|4dx|dolby|showtimes?|now\s+playing|sold\s+out|"
    r"letterboxd|boxd\.it|reviews?|reviewed|rotten\s+tomatoes|cinemascore|grossed|debut(?:ed|s)?|"
    r"amc|regal|cineworld|odeon|alamo\s+drafthouse|alamo|cinemark|vue|everyman|cineplex)\b"
    r"|\$\s?\d"
)

RULES = {
    "the_odyssey": {
        # collision: Homer's poem and other things called "Odyssey"
        "title": rx(r"odyssey"),
        "strong": rx(r"odyssey\s*\(\s*2026\s*\)|odyssey\s*2026|theodysseymovie|"
                     r"nolan['’]?s\s+(?:the\s+)?odyssey"),
        "people": rx(r"\b(?:christopher\s+nolan|nolan|matt\s+damon|anne\s+hathaway|tom\s+holland|"
                     r"zendaya|robert\s+pattinson|charlize\s+theron|lupita\s+nyong['’]?o|elliot\s+page|"
                     r"travis\s+scott|john\s+leguizamo|jon\s+bernthal|mia\s+goth|samantha\s+morton)\b"),
        "specific": rx(r"\b(?:movies?|films?|adaptation|casting|the\s+cast|performances?|acting|actors?|"
                       r"scenes?|cgi|effects|cinematography|director|oppenheimer|interstellar|inception|"
                       r"tenet|dunkirk|dark\s+knight)\b|"
                       r"\b(?:saw|seen|see|seeing|watched|watching|watch)\s+[\"'‘’“”]?(?:the\s+)*odyssey|"
                       r"\b(?:see|saw|seen|watch|watched|watching)\s+it\b"),
        "exclude": rx(r"space\s+odyssey|mario\s+odyssey|assassin['’]?s\s+creed|honda|minivan"),
    },
    "spider_man_brand_new_day": {
        # collision: Spider-Man games, comics, and the older films
        "title": rx(r"spider[-\s]?man|spidey|brand\s*new\s*day"),
        "strong": rx(r"spider[-\s]?man\s*:?\s*brand\s*new\s*day|brand\s*new\s*day\s*\(\s*2026\s*\)|"
                     r"spidermanbnd"),
        "people": rx(r"\b(?:tom\s+holland|zendaya|sadie\s+sink|jon\s+bernthal|jacob\s+batalon|"
                     r"destin\s+daniel\s+cretton|cretton|mark\s+ruffalo|tramell\s+tillman)\b"),
        "specific": rx(r"\b(?:bnd|mcu|punisher)\b|spider[-\s]?man\s*(?:4|four)\b|"
                       r"\b(?:new|latest)\s+spider[-\s]?man|"
                       r"spider[-\s]?man.*brand\s*new\s*day|brand\s*new\s*day.*spider[-\s]?man",
                       re.DOTALL),
        "exclude": rx(r"spider[-\s]?verse|\bps5\b|playstation|insomniac|video\s*game"),
    },
    "moana_live_action": {
        # collision: the 2016 animated film and Moana 2
        "title": rx(r"\bmoana"),
        "strong": rx(r"moana\s*\(\s*2026\s*\)|moana\s*2026|live[-\s]?action\s+moana|"
                     r"moana\s*\(?\s*live[-\s]?action|moana\s+remake|moana(?:liveaction|remake)"),
        "people": rx(r"\b(?:catherine\s+laga['’]?aia|laga['’]?aia|thomas\s+kail|john\s+tui|"
                     r"frankie\s+adams|rena\s+owen)\b"),
        "specific": rx(r"live[-\s]?action|\bremakes?\b|\b2026\b"),
        "exclude": rx(r"moana\s+pozzi|moana\s+hope"),
    },
}


# Shared for all films: a cinema-going verb or "new" directly before the title,
# e.g. "saw Spider-Man", "went to see The Odyssey", "the new 'Moana'".
TITLE_CORE = {
    "the_odyssey": r"odyssey",
    "spider_man_brand_new_day": r"spider[-\s]?man|spidey|brand\s*new\s*day",
    "moana_live_action": r"moana",
}
RELEASE_CUE = {
    slug: rx(r"\b(?:saw|seen|seeing|went\s+to\s+see|go\s+see|going\s+to\s+see|new)\s+"
             r"[\"'‘’“”]?(?:the\s+)*[\"'‘’“”]?(?:" + core + r")")
    for slug, core in TITLE_CORE.items()
}


def relevant_rule(slug: str, row: dict) -> str:
    """Return the reason a post qualifies for this film, or '' if it does not."""
    rules = RULES[slug]
    text = row.get("post_text", "")
    combined = " ".join([text, row.get("embedded_title", ""), row.get("embedded_description", "")])
    if not rules["title"].search(combined):
        return ""
    if rules["strong"].search(combined):
        return "full_title"
    has_people = bool(rules["people"].search(combined))
    if rules["exclude"].search(combined) and not has_people:
        return ""
    if has_people:
        return "title_plus_cast_or_crew"
    if rules["specific"].search(combined):
        return "title_plus_film_specific_cue"
    if RELEASE_CUE[slug].search(combined):
        return "title_plus_viewing_cue"
    if THEATRICAL.search(combined):
        return "title_plus_theatrical_cue"
    return ""


# ---------------------------------------------------------------------------
# FIX 2: cleaning helpers, applied to the whole pool.
# ---------------------------------------------------------------------------
URL_RE = rx(r"(?:https?://|www\.)\S+|\b[\w.-]+\.(?:com|org|net|io|ly|be|co|social|app|tv|gy|uk|ca|us|it)(?:/\S*)?")
BARE_URL = rx(r"^(?:https?://|www\.)?[a-z0-9.-]+\.[a-z]{2,}(?:/\S*)?$")
# FIX 2: v1 required a colon ("Published on:"), so "Published on Saturday, July 11" slipped through.
FEED_METADATA_LINE = rx(r"^(?:(?:by|source|date|author)\s*:|(?:published|posted|updated)(?:\s+on)?\b)")

def non_substantive_reason(row: dict) -> str:
    """Feed attribution with no commentary, or a post that is only link(s)."""
    text = row["post_text"].strip()
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if lines and lines[0].lower().startswith("feed:"):
        metadata_only = all(
            FEED_METADATA_LINE.match(line) or all(
                BARE_URL.fullmatch(token.strip(".,!?()[]{}<>\"'")) for token in line.split()
            )
            for line in lines[1:]
        )
        if metadata_only:
            return "feed_attribution_only"
    tokens = text.split()
    if tokens and all(BARE_URL.fullmatch(t.strip(".,!?()[]{}<>\"'")) for t in tokens):
        return "bare_link_only"
    return ""


def utc_datetime(value) -> datetime | None:
    s = str(value or "")
    try:
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        try:
            dt = datetime.fromisoformat(s[:10])
        except ValueError:
            return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def preview(post: dict) -> tuple[str, str, str]:
    """Only reads previews already included in JSON, never accesses URLs."""
    for obj in ((post.get("record") or {}).get("embed"), post.get("embed")):
        if isinstance(obj, dict) and isinstance(obj.get("external"), dict):
            e = obj["external"]
            return str(e.get("title") or ""), str(e.get("description") or ""), str(e.get("uri") or "")
    return "", "", ""


def normalize(slug: str, post: dict) -> tuple[dict | None, str]:
    """Return (row, '') or (None, reason it was dropped)."""
    record = post.get("record") or {}
    langs = record.get("langs") or []
    if not any(str(x).lower().startswith("en") for x in langs):
        return None, "not_tagged_english"
    created = utc_datetime(record.get("created_at"))
    if created is None:
        return None, "no_valid_date"
    day = created.date().isoformat()
    cfg = MOVIES[slug]
    if not cfg["start"] <= day < cfg["end"]:
        return None, "outside_window"
    uri = str(post.get("uri") or "")
    body = str(record.get("text") or "").strip()
    if not uri or not body:
        return None, "empty_text"
    title, description, link = preview(post)
    handle = str((post.get("author") or {}).get("handle") or "")
    did = uri.split("/")[2] if uri.startswith("at://") else ""
    url = f"https://bsky.app/profile/{handle or did}/post/{uri.rsplit('/', 1)[-1]}"
    return {"movie_slug": slug, "movie": cfg["name"], "date_utc": day,
            "created_at_utc": created.isoformat(), "author": did or handle,
            "post_text": body, "embedded_title": title,
            "embedded_description": description, "embedded_url": link,
            "post_url": url, "uri": uri}, ""


def word_count(row: dict) -> int:
    return len(row["post_text"].split())


def sample_eligible(qualified: list[dict]) -> list[dict]:
    """FIX 3: posts long enough to annotate. Keeps the URI order of `qualified`, so the
    seeded sample is identical to drawing from the old (pre-filtered) pool."""
    return [row for row in qualified if word_count(row) > MIN_WORDS]


def build_pool(slug: str, posts: list) -> tuple[dict, list[dict]]:
    """FIX 2: screen the whole pool, then apply relevance rules. Returns (stats, qualified)."""
    removed = Counter()
    by_uri = {}
    for post in posts:
        if not isinstance(post, dict):
            continue
        row, why = normalize(slug, post)
        if row is None:
            removed[why] += 1
        else:
            if row["uri"] in by_uri:
                removed["duplicate_uri"] += 1
            by_uri[row["uri"]] = row
    eligible = [by_uri[u] for u in sorted(by_uri)]

    cleaned = []
    for row in eligible:
        why = non_substantive_reason(row)
        if why:
            removed[why] += 1
            continue
        cleaned.append(row)

    qualified = []
    for row in cleaned:
        reason = relevant_rule(slug, row)
        if reason:
            qualified.append({**row, "filter_reason": reason})
        else:
            removed["failed_relevance_rule"] += 1
    qualified.sort(key=lambda r: r["uri"])  # stable order so the seed reproduces the sample

    long_enough = sample_eligible(qualified)
    authors = Counter(r["author"] for r in qualified)
    stats = {
        "raw_retrieved_posts": len(posts),
        "eligible_english_unique_posts": len(eligible),
        "cleaned_posts": len(cleaned),
        "rule_qualified_posts": len(qualified),
        "removed_by_reason": dict(sorted(removed.items())),
        "eligible_daily_counts": daily_counts(eligible),
        "rule_qualified_daily_counts": daily_counts(qualified),
        # FIX 3: same counts without short posts (robustness check, and the pool the sample is drawn from)
        "rule_qualified_posts_over_10_words": len(long_enough),
        "relevant_posts_10_or_fewer_words": len(qualified) - len(long_enough),
        "rule_qualified_daily_counts_over_10_words": daily_counts(long_enough),
        "relevance_rule_counts": dict(sorted(Counter(r["filter_reason"] for r in qualified).items())),
        "unique_authors_qualified": len(authors),
        "top_authors_qualified": [{"author": a, "posts": n} for a, n in authors.most_common(10)],
    }
    return stats, qualified


def write_tsv(path: Path, fields: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields, delimiter="\t", extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            output_row = dict(row)
            if isinstance(output_row.get("post_text"), str):
                output_row["post_text"] = re.sub(r"\s+", " ", output_row["post_text"]).strip()
            writer.writerow(output_row)


def daily_counts(rows: list[dict]) -> dict[str, int]:
    return dict(sorted(Counter(r["date_utc"] for r in rows).items()))


def run(raw_dir: Path, out_dir: Path, seed: int) -> None:
    report = {
        "random_seed": seed,
        "sampling_method": (
            "Per film: merge all search queries; deduplicate URI; require English tag and the "
            "seven-day release window; drop feed-attribution-only and link-only posts from the whole "
            "pool; apply the shared relevance logic. rule_qualified_posts is the coverage count "
            "(all lengths). Each film's annotation quota is then drawn uniformly at random from its "
            "qualified posts with more than 10 whitespace-delimited words; the "
            f"{TOTAL_OPEN_CODING}-post open-coding "
            f"subset is drawn at random from the {TOTAL_SELECTED} using fixed film quotas."
        ),
        "total_selected": TOTAL_SELECTED,
        "total_open_coding": TOTAL_OPEN_CODING,
        "coverage": {},
        "movies": {},
        "limitations": [
            "Rule-qualified means likely relevant, not human verified; estimate precision with relevance_check.",
            "Keyword rules may miss indirect discussion; recall can differ by film.",
            "The annotation sample excludes posts of 10 or fewer words, so short reactions are "
            "under-represented in topic results; coverage counts include them (see "
            "rule_qualified_posts_over_10_words for the count without them).",
            "The annotation sample covers the focal film only; quotas are not coverage estimates.",
            "Retrieved Bluesky search volume is not guaranteed to be exhaustive (see possibly_truncated_chunks "
            "in the collector summaries).",
            "Language relies on the API-provided language tag and may contain errors.",
            "Relevance can rest on link-preview text that coders do not see in the TSV.",
            "Duplicate texts posted under different post IDs are not removed.",
        ],
    }

    qualified_by_movie, sampleable_by_movie = {}, {}
    for slug, cfg in MOVIES.items():
        source = raw_dir / f"{slug}.json"
        if not source.is_file():
            raise FileNotFoundError(f"Full data file missing: {source}")
        posts = json.loads(source.read_text(encoding="utf-8"))
        if not isinstance(posts, list):
            raise ValueError(f"Expected a JSON list of posts in {source}")
        stats, qualified = build_pool(slug, posts)
        sampleable = sample_eligible(qualified)
        if len(sampleable) < cfg["n"]:
            raise RuntimeError(f"{cfg['name']}: only {len(sampleable)} sample-eligible posts, {cfg['n']} needed.")
        qualified_by_movie[slug] = qualified
        sampleable_by_movie[slug] = sampleable
        report["movies"][slug] = {
            "name": cfg["name"],
            "search_queries": cfg["queries"],
            "window_start_inclusive_utc": cfg["start"],
            "window_end_exclusive_utc": cfg["end"],
            **stats,
            "selected_for_annotation": cfg["n"],
            "selected_for_open_coding": cfg["open_n"],
        }
        print(f"{cfg['name']}: raw {stats['raw_retrieved_posts']:,} | eligible "
              f"{stats['eligible_english_unique_posts']:,} | cleaned {stats['cleaned_posts']:,} | "
              f"qualified {stats['rule_qualified_posts']:,} | over 10 words "
              f"{stats['rule_qualified_posts_over_10_words']:,} | selecting {cfg['n']}")

    total = sum(len(q) for q in qualified_by_movie.values())
    total_long = sum(len(q) for q in sampleable_by_movie.values())
    report["coverage"] = {
        MOVIES[s]["name"]: {
            "rule_qualified_posts": len(q),
            "share_of_three_films": round(len(q) / total, 4) if total else 0,
            "rule_qualified_posts_over_10_words": len(sampleable_by_movie[s]),
            "share_over_10_words": round(len(sampleable_by_movie[s]) / total_long, 4) if total_long else 0,
        }
        for s, q in qualified_by_movie.items()
    }

    # Sampling: the pools are already clean, so no replacement step is needed.
    rng = random.Random(seed)
    selected = []
    for slug, cfg in MOVIES.items():
        sample = rng.sample(sampleable_by_movie[slug], cfg["n"])
        report["movies"][slug]["selected_daily_counts"] = daily_counts(sample)
        selected.extend(sample)
    if len({p["uri"] for p in selected}) != TOTAL_SELECTED:
        raise RuntimeError("Same post selected twice across films. Inspect overlapping URIs.")

    rng.shuffle(selected)
    final = [{**row, "post_id": f"P{i:04d}", "relevance_check": "", "topic_code": ""}
             for i, row in enumerate(selected, start=1)]

    open_coding = []
    for slug, cfg in MOVIES.items():
        pool = [row for row in final if row["movie_slug"] == slug]
        open_coding.extend(rng.sample(pool, cfg["open_n"]))
    rng.shuffle(open_coding)

    assert len(final) == TOTAL_SELECTED and len(open_coding) == TOTAL_OPEN_CODING
    assert {p["uri"] for p in open_coding}.issubset({p["uri"] for p in final})

    fields = ["post_id", "movie", "date_utc", "post_text", "post_url",
              "uri", "filter_reason", "relevance_check", "topic_code"]
    out_dir.mkdir(parents=True, exist_ok=True)
    write_tsv(out_dir / "final_500_posts.tsv", fields, final)
    write_tsv(out_dir / "open_coding_200.tsv", fields, open_coding)
    (out_dir / "sampling_summary.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print("\nCoverage (rule-qualified posts; in brackets: without posts of 10 or fewer words):")
    for name, c in report["coverage"].items():
        print(f"  {name}: {c['rule_qualified_posts']:,} ({c['share_of_three_films']:.1%})  "
              f"[{c['rule_qualified_posts_over_10_words']:,} ({c['share_over_10_words']:.1%})]")
    print(f"\nSaved final_500_posts.tsv, open_coding_200.tsv, sampling_summary.json in {out_dir}")
    print("Note: selected posts still require human relevance checks during annotation.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", type=Path, default=PROJECT_ROOT / "data/raw/bluesky_release_week_v2",
                        help="Directory holding the three full movie JSON dumps")
    parser.add_argument("--out-dir", type=Path, default=PROJECT_ROOT / "data/processed",
                        help="Directory where the three output files are created")
    parser.add_argument("--seed", type=int, default=SEED)
    args = parser.parse_args()
    run(args.raw_dir, args.out_dir, args.seed)


if __name__ == "__main__":
    main()
