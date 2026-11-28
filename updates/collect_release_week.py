"""Collect Bluesky search results for the first seven UTC days of each film (v2).

Run from the repository:  python scripts/collect_release_week.py
Optional:                 python scripts/collect_release_week.py --movie the_odyssey

What changed from v1
  * Every film is searched with the same kind of query list (data/movie_data.json,
    "search_queries"). Results from all queries are merged and de-duplicated by URI.
  * Each day is split into 6-hour chunks so no single search has to page through a
    whole release day.
  * Output goes to data/raw/bluesky_release_week_v2/ and every saved day file is
    tagged with a hash of the query list. Changing the queries therefore triggers a
    fresh download instead of silently reloading old results. The v1 folder is
    left untouched.
  * The summary records, per query, how many posts it found, and flags any chunk
    where Bluesky reported more hits than were returned (possible truncation).

Search results are candidates, not verified movie-related posts or a full census.
"""
import argparse
import hashlib
import json
import os
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from atproto import Client
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "data" / "raw" / "bluesky_release_week_v2"
PAGE_SIZE = 100
MAX_ATTEMPTS = 4
CHUNK_HOURS = 6
DAYS = 7


def save_json(path, data):
    """Write atomically so an interrupted write is not a completed checkpoint."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(".tmp")
    with temp.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    temp.replace(path)


def queries_for(movie):
    """The movie's query list; falls back to the v1 single query or the quoted title."""
    if movie.get("search_queries"):
        return list(movie["search_queries"])
    if movie.get("search_query"):
        return [movie["search_query"]]
    return [f'"{movie["movie_name"]}"']


def query_tag(queries):
    return hashlib.sha1(json.dumps(queries).encode("utf-8")).hexdigest()[:8]


def iso(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def search_chunk(client, query, since, until):
    """Page through one query for one time chunk. Returns (posts by URI, log entry)."""
    params = {
        "q": query,
        "since": iso(since),
        "until": iso(until),
        "lang": "en",
        "sort": "latest",
        "limit": PAGE_SIZE,
    }
    posts, cursors, pages, hits_total = {}, set(), 0, None
    while True:
        for attempt in range(MAX_ATTEMPTS):
            try:
                response = client.app.bsky.feed.search_posts(params)
                break
            except Exception as exc:
                if attempt == MAX_ATTEMPTS - 1:
                    raise RuntimeError(
                        f"Search failed for {query!r} {iso(since)}; day not marked complete."
                    ) from exc
                delay = 2 ** (attempt + 1)
                print(f"Request failed ({type(exc).__name__}); retrying in {delay}s", flush=True)
                time.sleep(delay)
        pages += 1
        if hits_total is None:
            hits_total = getattr(response, "hits_total", None)
        for post in response.posts:
            posts[post.uri] = post.model_dump(mode="json")
        cursor = response.cursor
        if not cursor or not response.posts:
            break
        if cursor in cursors:
            raise RuntimeError(f"Repeated cursor for {query!r} {iso(since)}; day not marked complete.")
        cursors.add(cursor)
        params["cursor"] = cursor
        time.sleep(0.5)
    log = {
        "query": query,
        "since": iso(since),
        "until": iso(until),
        "pages": pages,
        "unique_returned": len(posts),
        "hits_total_reported": hits_total,
        "possibly_truncated": bool(hits_total and hits_total > len(posts)),
    }
    print(f"  {query!r} {iso(since)}: {pages} pages, {len(posts)} posts", flush=True)
    return posts, log


def collect_day(client, queries, day):
    """All queries x all chunks for one UTC day, merged by URI."""
    merged, logs = {}, []
    start = datetime(day.year, day.month, day.day, tzinfo=timezone.utc)
    for query in queries:
        for i in range(24 // CHUNK_HOURS):
            since = start + timedelta(hours=i * CHUNK_HOURS)
            until = since + timedelta(hours=CHUNK_HOURS)
            posts, log = search_chunk(client, query, since, until)
            logs.append(log)
            for uri, post in posts.items():
                if uri not in merged:
                    merged[uri] = post
                    merged[uri]["_matched_queries"] = []
                if query not in merged[uri]["_matched_queries"]:
                    merged[uri]["_matched_queries"].append(query)
    return {"queries": queries, "chunks": logs, "posts": list(merged.values())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--movie", help="Collect only this movie_id (default: all movies)")
    args = parser.parse_args()
    with (ROOT / "data" / "movie_data.json").open(encoding="utf-8") as f:
        movies = json.load(f)["movies"]
    if args.movie:
        movies = [m for m in movies if m["movie_id"] == args.movie]
        if not movies:
            parser.error("Unknown movie_id; check data/movie_data.json")
    load_dotenv(ROOT / ".env")
    handle = os.getenv("BLUESKY_HANDLE")
    password = os.getenv("BLUESKY_APP_PASSWORD")
    if not handle or not password:
        raise SystemExit("Set BLUESKY_HANDLE and BLUESKY_APP_PASSWORD in the root .env file.")
    client = Client()
    client.login(handle, password)

    for movie in movies:
        name, movie_id = movie["movie_name"], movie["movie_id"]
        queries = queries_for(movie)
        tag = query_tag(queries)
        release = date.fromisoformat(movie["release_date"])
        all_posts, daily_counts, chunk_logs = {}, {}, []
        print(f"\n{name}: queries {queries}", flush=True)
        for offset in range(DAYS):
            day = release + timedelta(days=offset)
            path = OUTPUT / movie_id / f"{day.isoformat()}_{tag}.json"
            if path.exists():
                with path.open(encoding="utf-8") as f:
                    day_data = json.load(f)
                print(f"Loading completed day: {name} | {day}", flush=True)
            else:
                print(f"Collecting: {name} | {day}", flush=True)
                day_data = collect_day(client, queries, day)
                save_json(path, day_data)
            daily_counts[day.isoformat()] = len(day_data["posts"])
            chunk_logs.extend(day_data["chunks"])
            for post in day_data["posts"]:
                all_posts[post["uri"]] = post

        per_query = {q: sum(q in p.get("_matched_queries", []) for p in all_posts.values())
                     for q in queries}
        save_json(OUTPUT / f"{movie_id}.json", list(all_posts.values()))
        summary = {
            "movie": name,
            "search_queries": queries,
            "since_inclusive_utc": release.isoformat() + "T00:00:00Z",
            "until_exclusive_utc": (release + timedelta(days=DAYS)).isoformat() + "T00:00:00Z",
            "daily_retrieved_counts": daily_counts,
            "unique_retrieved_posts": len(all_posts),
            "unique_posts_per_query": per_query,
            "possibly_truncated_chunks": [c for c in chunk_logs if c["possibly_truncated"]],
            "chunks": chunk_logs,
            "note": "Raw search candidates merged across queries; not proof of exhaustive coverage.",
        }
        save_json(OUTPUT / f"{movie_id}_summary.json", summary)
        print(json.dumps({k: v for k, v in summary.items() if k != "chunks"}, indent=2), flush=True)
    print("Requested collections finished.")


if __name__ == "__main__":
    main()
