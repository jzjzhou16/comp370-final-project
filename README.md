# Project 2: Movie Release Analysis

## Overview

Your team has been hired by a media company to understand social media
responses to three movies released in July 2026:

- _The Odyssey_
- _Spider-Man: Brand New Day_
- _Moana_ (live-action)

The analysis focuses on _Spider-Man: Brand New Day_ for topic development and
annotation, and compares its coverage with the other movies released around
the same time. This analysis will answer:

1. What aspect or topic of _Spider-Man: Brand New Day_ is the focus of each
   post?
2. How much coverage did each movie receive relative to the other movies?

Conduct the analysis and submit a report discussing the findings.

## Analysis details

### Platform and data collection

Collect posts from a social media platform. Reddit no longer accepts new Data
API access requests, so use it only if your group already has working Reddit
API credentials. Otherwise, consider a platform with free access, such as:

- **Bluesky** — post search requires a free account and an app password.
- **YouTube** — comments can be collected through the YouTube Data API, which
  has a free daily quota.

Justify the platform choice in the report's **Data** section.

Collect posts about all three movies for coverage comparison, using comparable
search procedures and the same seven-day release-relative window for each.
Annotate 500 posts about _Spider-Man: Brand New Day_; the coverage comparison
uses the cleaned, rule-qualified counts for all three films, not the annotation
sample sizes.

Set filters so that all collected posts have a very high likelihood of being
about one of the selected movies and are in English. Describe those filters and
any limitations in the report.

### Topic development and annotation

Use the post text and, when available, its title. You do not need to follow
links in posts.

1. Conduct open coding on **200 posts** to develop the topic categories.
2. Assign **exactly one topic** to each post.
3. Develop between **3 and 8 topics** in total.
4. After finalizing the topics, manually annotate all 500
   _Spider-Man: Brand New Day_ posts using the topic scheme.

Document the codebook and the annotation process in the report.
A team-ready starting point is in [the draft topic codebook](docs/topic-codebook-draft.md);
revise it after independently coding a shared pilot sample.

### Topic characterization

For each topic category:

- Calculate the **10 words with the highest TF-IDF scores**.
- Use an LLM (for example, ChatGPT, Claude, or Gemini) to write a representative
  summary of the category.
- Report the LLM/model used and the exact prompt supplied.

## Report

Discuss the findings, including the topics identified, the relative coverage
received by the selected movies, and the methods and limitations that affect
those comparisons. Include the platform justification, collection filters and
sampling procedure, topic codebook and annotation process, TF-IDF results, and
the LLM model and prompt.

## Bluesky collection scripts

The shared movie configuration is `data/movie_data.json`. The collector uses
the search queries, release dates, and movie IDs from this file. Each film is
searched with a consistent strategy (short title, spelling/title variants,
and hashtag form where available); query results are merged and deduplicated.
The builder reports cleaned, rule-qualified counts for all three films and
selects 500 _Spider-Man: Brand New Day_ posts, including a random 200-post
subset for open coding. The other films are used for coverage comparison only.

Install the collector dependencies:

```bash
python3 -m pip install atproto python-dotenv
```

Create a Bluesky **app password** from your account settings and set it with
your handle in a root `.env` file:

```text
BLUESKY_HANDLE=your-handle.bsky.social
BLUESKY_APP_PASSWORD=your-app-password
```

No separate Bluesky API key is used. Keep `.env` private and do not commit it.
Collect posts for the first seven days after each release:

```bash
python3 scripts/collect_release_week.py
```

To collect one movie, use its ID from `data/movie_data.json`, for example:

```bash
python3 scripts/collect_release_week.py --movie spider_man_brand_new_day
```

For the coverage comparison, collect all three films before building:

```bash
python3 scripts/collect_release_week.py
```

The collector saves resumable, six-hour query chunks in
`data/raw/bluesky_release_week_v2/` and reports any chunks that Bluesky may
have truncated. Run the builder after the three collections complete:

```bash
python3 scripts/build_movie_dataset.py
```

The builder applies the same relevance framework to each film: a title match
plus an unambiguous title, cast/crew, film-specific, viewing, or theatrical
release cue. It removes feed-attribution-only and standalone-link posts and
counts every rule-qualified post for coverage, regardless of length. The
annotation sample requires more than 10 whitespace-delimited words so very
short posts are excluded from coding, not coverage. The summary also reports
the over-10-word count as a robustness comparison. These are rule-qualified
estimates, not a census or human-verified counts; inspect sampled posts before
coding and report remaining recall and search-index limitations. Exported post
text has embedded whitespace collapsed to spaces for spreadsheet readability;
this does not add spreadsheet font colors, which TSV files cannot store.
Positive and negative opinions are both retained.

Coverage counts are in `data/processed/sampling_summary.json` under
`coverage` and each movie's `rule_qualified_posts`. The equal-length windows
are not the same calendar dates, so disclose that calendar events and platform
conditions may differ.
