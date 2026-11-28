# Dataset fixes: comparable searches and clean coverage counts

This update fixes two problems in the data pipeline. Both affect the **coverage** half of our research question.

| Issue | Problem | Effect |
|---|---|---|
| **1. Searches weren't comparable** | Each film was searched differently. `"The Odyssey"` (a common phrase) returned 30,801 posts, half of them filtered out (Homer etc.). `"Spider-Man: Brand New Day"` (exact full title) returned only 5,449, and 92% passed the filter, suggesting it missed posts that don't write the full title ("the new Spider-Man was great"). | Odyssey looked like ~3× Spider-Man's coverage (14,943 vs 4,983), mostly because of the search terms. |
| **2. Junk counted in the pools** | The link-only and "Feed:" bot screen only ran on the 500 sampled posts, not on the full pools used for coverage. The feed regex also missed "Published on Saturday…" (no colon). One bot (longtail-news) was ~1 in 8 of the Moana posts first drawn. | Coverage counts were inflated by bot and link-only posts. |

The equal 167/167/166 quotas are kept: a proportional split would give Moana only ~27 posts.

---

## What changed in each file

### `data/movie_data.json`

- **[Issue 1]** `search_query` (one term) became `search_queries` (a list). Every film follows the same template: short name, spelling variants, subtitle, hashtag form.
  - Odyssey: `Odyssey`, `TheOdyssey`
  - Spider-Man: `Spider-Man`, `Spiderman`, `"Brand New Day"`, `SpiderManBrandNewDay`
  - Moana: `Moana`, `Moana2026`
- **[Issue 1]** Added a `_search_rule` note at the top explaining the template (useful for the Data section).
- Quotas (167/167/166, 67/67/66) and release dates are unchanged.

### `scripts/collect_release_week.py`

All changes are for **Issue 1**. They make the broader searches work and let us check that collection was even across films.

- **Runs every search per film and merges the results.** Posts found by more than one search are kept once. Each post records which searches found it (`_matched_queries`), so we can report how much `Spider-Man` added beyond the full title.
- **6-hour chunks instead of whole days.** Broad searches return many more posts, and smaller chunks make it less likely a search gets cut off. A cut-off would undercount the biggest film, which recreates the same bias.
- **Truncation warning.** If Bluesky reports more hits than it returned, the chunk is flagged as `possibly_truncated` in the summary.
- **New output folder (`data/raw/bluesky_release_week_v2/`), with the search list encoded in each file name.** Without this, the script would silently reload the old narrow-search files. The old data in `bluesky_release_week/` is untouched.
- **The summary adds** the searches used, posts per search, and any truncated chunks.
- Unchanged: English-only, newest first, 7 days from release, retries.

### `scripts/build_movie_dataset.py`

**For Issue 1 (the same filter logic for every film):**

- **New `RULES` table with the same five parts for each film:**
  - `title`: the film is named
  - `strong`: an unambiguous full title, enough on its own (e.g. "Spider-Man: Brand New Day", "Moana (2026)")
  - `people`: that film's cast and crew
  - `specific`: cues that separate it from its name clash (Homer's poem, other Spider-Man media, the animated Moana films)
  - `exclude`: other works (Space Odyssey, Honda Odyssey, Spider-Verse, Spider-Man video games)
- **Two shared cue lists, identical for all films:**
  - `RELEASE_CUE`: "saw / went to see / the new" + title
  - `THEATRICAL`: tickets, box office, theater, review, Letterboxd, AMC…
- **`relevant_rule()` applies that same logic to every film,** replacing the three hand-built rules.
- **Opinion words removed** (great, bad, loved, hated…), so they no longer count as evidence that a post is about the film.

**For Issue 2 (junk counted in the pools):**

- **New `build_pool()` function.** It runs the link-only and "Feed:" screen on the **whole pool** before applying the relevance rule and counting. `rule_qualified_posts`, the coverage number, now excludes those posts.
- **Feed regex fixed.** "Published on Saturday…" (no colon) is now recognized, so the longtail-news posts get caught.
- **The replace-after-sampling step is gone,** since the pool is already screened.
- **Summary additions** in `sampling_summary.json`:
  - `removed_by_reason`: how many posts each step removed
  - `unique_authors_qualified` and `top_authors_qualified`: to spot remaining bot accounts
  - `coverage`: each film's qualified count and share of the three-film total

**Other:**

- Dates are now parsed properly in UTC for the 7-day window check.
- The `limitations` list includes the remaining known issues (see below).
- Unchanged: seed (3702026), quotas, how the 500 and 200 are drawn, output file names, and **TSV columns** (same format as before).

### `tests/test_build_movie_dataset.py`

- **[Issue 1]** For each film, tests that real film posts are kept and false matches are rejected. Several use real posts from our current sample.
- **[Issue 2]** Tests that "Published on Saturday…" is flagged as feed metadata, and a pool test showing feed and link-only posts are removed **before** the count.
- The original test cases are still covered (generic "odyssey" rejected, a negative review still counts, "a brand new day" rejected, animated Moana rejected).
- 9 tests, all passing.

---

## Notes for whoever re-runs it

- **Collection needs to be redone** with the new searches. The new raw data goes into a separate `bluesky_release_week_v2` folder, so the old data isn't touched.
- **Try one film first** (Spider-Man is the biggest): the new collection script hasn't been run against the live Bluesky API yet. Finished days are saved, so an interrupted run picks up where it stopped.
- **Expected time:** the broader searches return more posts, so collection may take roughly 20 minutes to 1.5 hours. That's an estimate; timing one day first gives a better idea.
- **Outputs:** by default the builder writes to `data/processed/`, so the current TSVs directly in `data/` are not overwritten.
- **Save annotation work first** if outputs will replace the current TSVs, including any copies coded in Excel or Google Sheets. The new sample is a fresh random draw; match carried-over codes by the `uri` column, since post IDs change between runs.
- **Coverage numbers** for the report are in `sampling_summary.json` → `coverage`, plus each film's `rule_qualified_posts` and `rule_qualified_daily_counts`.
- **How to tell it worked:** Spider-Man's raw count should be well above 5,449, its filter pass rate should move closer to the other films', and `possibly_truncated_chunks` should be empty (if not, note it as a limitation).

---

## Known limitations not fixed (write these up in the report)

- Some posts qualify through link-preview text that coders don't see in the TSV.
- Duplicate texts posted under different post IDs (copy-paste) are not removed.
- Language relies on the author's tag, so a few non-English posts may remain.
- No search catches every post, and Bluesky's pagination isn't guaranteed to be exhaustive.
- Suggested check for the Data section: hand-check ~50 posts the filter kept and ~50 it rejected per film, then report how often it was right and how much it missed.

## Other notes

- `scripts/get_bluesky_posts.py` appears to be an older version (3,000-post cap, different window). Don't use its counts.
- These changes were drafted with help from Claude, so list that in the report's AI disclosure section.
