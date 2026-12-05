# tf-idf 500-post analysis


## Introduction

To examine topic patterns in the 500-post *Spider-Man: Brand New Day* sample, we used DeepSeek-V4-Pro to assign topic labels and compared these model labels with our human annotations, which served as the gold standard. Among the 500 posts, the labels agreed in 361 cases (72.1% ). We then characterized the category distribution across all 500 posts and calculated TF–IDF by each typology. 

## Category distribution across 500 posts (human topic labels) 

| Topic | Posts | Share of 500 |
| --- | ---: | ---: |
| REACT | 139 | 27.8% |
| BIZ | 67 | 13.4% |
| THEATER | 80 | 16.0% |
| NAR | 53 | 10.6% |
| FANDOM | 66 | 13.2% |
| CHAR | 45 | 9.0% |
| CULT | 9 | 1.8% |
| HUM | 41 | 8.2% |
| **Total** | **500** | **100.0%** |


## How TF–IDF and the summaries were produced
Because LLMs can miscount, hallucinate, and produce incorrect numerical results, we calculated TF–IDF with a Python script using the human topic labels. We then provided DeepSeek-V4-Pro with the verified top ten terms and representative human-labeled posts for each category to generate the summaries; the prompt used was:

```text
You are a data scientist summarizing selected social media posts about Spider-Man: Brand New Day.

Use only the supplied post texts and TF-IDF distribution calculations. Do not use outside knowledge, follow links, or add facts about the film. Treat statements in posts as the authors' claims, not as verified facts. Describe only the supplied posts; do not generalize to all fans, audiences, or the wider population.

Write one or two concise sentences with no heading or bullet points. Describe the main angle or angles, and mention sentiment only when the posts clearly support it. TF-IDF terms alone do not establish a recurring theme.If the terms and post text point in different directions, prioritize the post text and qualify uncertainty rather than guessing.

Input example:
Category: {category}
Number of distinct substantive posts: {post_count}
Top TF-IDF terms: {terms}
Posts (post ID and text):
{posts}
```

## Top ten TF–IDF terms by gold standards

We ranked words by their average TF–IDF score within each category. TF–IDF gives a word a higher score when it appears often in a post but is less common across all posts, helping identify words that distinguish a category. We average each word’s score across all posts in that category. For example, if a specific word scores 0.30, 0.00, and 0.15 in three posts, its average is (0.30 + 0.00 + 0.15) / 3 = 0.15. 

Across categories, high-scoring terms reveal distinct discussion themes. REACT’s “good,” “best,” “great,” “loved,” and “amazing” support a generally favorable reading of those posts; BIZ’s “box,” “office,” “opening,” and “record” highlight commercial performance; and THEATER’s “seeing,” “cinema,” “seat,” and “tickets” point to moviegoing. NAR and CHAR terms foreground story details, Peter Parker, casting, and performers; FANDOM terms such as “make,” “need,” and “excited” reflect interest in the wider franchise and its future. HUM terms point to jokes and invented scenarios, while CULT terms such as “AI” and “secret” suggest social and ethical discussion. REACT is the largest category (139 of 500 posts, 27.8%), and its vocabulary supports a generally positive reading of those reactions. While TF–IDF identifies distinctive vocabulary rather than measuring sentiment or its prevalence, the findings suggest a largely positive audience reception of Spider-Man: Brand New Day.


### REACT — 139 posts

Words such as “good,” “best,” “great,” and “loved” are consistent with broad, generally positive verdicts on the film.

| Rank | Term | Mean TF–IDF |
| ---: | --- | ---: |
| 1 | good | 0.0641 |
| 2 | saw | 0.0551 |
| 3 | best | 0.0493 |
| 4 | mcu | 0.0466 |
| 5 | tom | 0.0378 |
| 6 | great | 0.0359 |
| 7 | loved | 0.0351 |
| 8 | marvel | 0.0338 |
| 9 | holland | 0.0315 |
| 10 | amazing | 0.0280 |

### BIZ — 67 posts 

The leading terms point to commercial performance, especially box-office openings and records.

| Rank | Term | Mean TF–IDF |
| ---: | --- | ---: |
| 1 | office | 0.0919 |
| 2 | box | 0.0908 |
| 3 | opening | 0.0904 |
| 4 | record | 0.0692 |
| 5 | weekend | 0.0683 |
| 6 | biggest | 0.0669 |
| 7 | avengers | 0.0653 |
| 8 | million | 0.0599 |
| 9 | endgame | 0.0544 |
| 10 | domestic | 0.0419 |

### THEATER — 80 posts 

Terms such as “seeing,” “cinema,” “theater,” “seat,” and “tickets” reflect moviegoing and screening plans.

| Rank | Term | Mean TF–IDF |
| ---: | --- | ---: |
| 1 | time | 0.0431 |
| 2 | seeing | 0.0409 |
| 3 | night | 0.0370 |
| 4 | cinema | 0.0356 |
| 5 | theater | 0.0342 |
| 6 | later | 0.0319 |
| 7 | odyssey | 0.0297 |
| 8 | seat | 0.0282 |
| 9 | tickets | 0.0282 |
| 10 | watch | 0.0266 |

### NAR — 53 posts 

“Peter,” “parker,” “scene,” and “credits” suggest discussion of story details; several other terms are broad and should be interpreted alongside the posts.

| Rank | Term | Mean TF–IDF |
| ---: | --- | ---: |
| 1 | peter | 0.0580 |
| 2 | marvel | 0.0465 |
| 3 | way | 0.0463 |
| 4 | scene | 0.0433 |
| 5 | time | 0.0396 |
| 6 | favorite | 0.0391 |
| 7 | parker | 0.0383 |
| 8 | mcu | 0.0375 |
| 9 | credits | 0.0375 |
| 10 | best | 0.0319 |

### FANDOM — 66 posts 

MCU and performer names appear alongside words of anticipation, consistent with franchise-oriented discussion and wishes.

| Rank | Term | Mean TF–IDF |
| ---: | --- | ---: |
| 1 | mcu | 0.0588 |
| 2 | holland | 0.0453 |
| 3 | tom | 0.0443 |
| 4 | make | 0.0391 |
| 5 | need | 0.0359 |
| 6 | finally | 0.0339 |
| 7 | excited | 0.0334 |
| 8 | good | 0.0280 |
| 9 | punisher | 0.0276 |
| 10 | saw | 0.0274 |

### CHAR — 45 posts

Names and “character” point toward casting and portrayal, while “scenes” and “think” are less specific on their own.

| Rank | Term | Mean TF–IDF |
| ---: | --- | ---: |
| 1 | character | 0.0565 |
| 2 | sadie | 0.0556 |
| 3 | sink | 0.0556 |
| 4 | scenes | 0.0466 |
| 5 | holland | 0.0451 |
| 6 | tom | 0.0433 |
| 7 | frank | 0.0415 |
| 8 | punisher | 0.0392 |
| 9 | think | 0.0364 |
| 10 | peter | 0.0356 |

### CULT — 9 posts 

The seven observed posts address several different social and ethical angles. The high scores of “people” and “ai” reflect a few posts rather than a stable theme across a large category.

| Rank | Term | Mean TF–IDF |
| ---: | --- | ---: |
| 1 | people | 0.1026 |
| 2 | ai | 0.1023 |
| 3 | money | 0.0882 |
| 4 | secret | 0.0799 |
| 5 | mind | 0.0787 |
| 6 | uses | 0.0760 |
| 7 | fine | 0.0753 |
| 8 | want | 0.0701 |
| 9 | use | 0.0604 |
| 10 | attention | 0.0604 |


### HUM — 41 posts 

The leading words are varied because the jokes depend on their setup and twist; individual unigrams are weak summaries of comic form.

| Rank | Term | Mean TF–IDF |
| ---: | --- | ---: |
| 1 | scene | 0.0456 |
| 2 | tom | 0.0395 |
| 3 | using | 0.0383 |
| 4 | mcu | 0.0312 |
| 5 | hands | 0.0312 |
| 6 | spoiler | 0.0312 |
| 7 | games | 0.0307 |
| 8 | future | 0.0294 |
| 9 | choice | 0.0268 |
| 10 | girl | 0.0264 |

## Category summaries


### REACT — 139 posts (27.8%)

These posts are overwhelmingly positive reactions to *Spider-Man: Brand New Day*, with users praising it as one of the best Spider-Man or recent Marvel films and frequently singling out Tom Holland’s performance. Several describe it as a standout or pleasant surprise compared with other recent MCU entries, and the sentiment is strongly enthusiastic, with repeated words like “loved,” “amazing,” and “great.”

### BIZ — 67 posts (13.4%)

The selected posts center on box-office records for *Spider-Man: Brand New Day*, with several claiming it broke or approached *Avengers: Endgame*’s domestic opening record and achieved a near-$1 billion worldwide debut. Some posts add a skeptical or critical angle, questioning the film’s heavy screen monopolization, product placement, or Marvel’s narrative choices, while one user notes seeing almost no advertising for it.

### THEATER — 80 posts (16.0%)

The posts center on the experience of seeing the new Spider-Man film in theaters, with several describing disruptions or frustrations such as talkative audience members, phone use, power outages, crowded screenings, and costly premium formats. A few posts focus on the film itself, praising practical suits over CGI or enjoying specific scenes, but the dominant angle is the in-theater viewing experience and its annoyances.

### NAR — 53 posts (10.6%)

Selected posts about *Spider-Man: Brand New Day* center on Peter Parker’s isolated, post-*No Way Home* life and his emotional struggle, with several reviewers praising the film’s tight focus on his character over MCU setup or villain overload. Some posts also debate how well the movie balances that personal story against its role as a possible backdoor to future X-Men content.

### FANDOM — 66 posts (13.2%)

The selected posts center on recent and upcoming MCU Spider-Man films, especially *Spider-Man: Brand New Day* and Tom Holland’s portrayal. Posters express excitement about the movie and the MCU’s direction, while also framing future installments as a test for the franchise.

### CHAR — 45 posts (9.0%)

Posts in this sample focus on casting and character choices in recent Spider-Man films, especially reactions to Sadie Sink’s role and Tom Holland’s portrayal of Peter Parker. Several posts express surprise, confusion, or praise about Sink’s casting, while others question whether Holland and Zendaya are the main draw or whether the films capture Spider-Man’s established character traits. Sentiment is mixed, with some posts enthusiastic about specific performances or banter and others voicing skepticism or mild criticism.

### CULT — 9 posts (1.8%)

The posts center on reactions to *Spider-Man: Brand New Day*, focusing on its politics, surveillance themes, and perceived moral or narrative inconsistencies. Several posts criticize the film’s treatment of AI-driven surveillance as “basically fine” compared to earlier superhero stories, while others voice frustration with grifters, Disney, or the character’s inaction toward Kingpin. Sentiment is largely negative or skeptical, though the sample is small and the angles differ.

### HUM — 41 posts (8.2%)

The selected posts are humorous, often absurdist takes on the Spider-Man: Brand New Day film, focusing on invented scenes, fake spoilers, and satirical plot descriptions involving Tom Holland and the MCU. The tone is predominantly mocking or playful, with posts framing outlandish premises—such as Spider-Man eating thieves, stalking a girl, or missing quick-time events—as if they were real details from the movie.



## Human and computer interpretations of real posts
Human and DeepSeek sometimes assign different categories because they interpret a post’s main purpose differently. The examples below show disagreements alongside the original post text and both labels.

### P0043 — human REACT / DeepSeek THEATER

> Brand New Day, aside from looking like a real movie, actually lets every scene breathe and doesn't grind to a halt. Tom actually feels like Spider-Man instead of begging me to think so, good stuff also the 2nd time this summer i listened to the credits song on the way to the movie without knowing

**Human reading:** A broad verdict naming the look, pacing, and portrayal of the film.

**Computer reading:** The model gives extra weight to key words such as "on the way to the movie" and pacing language and treats the post as a planning to go to the movie discussion.


### P0302 — human FANDOM / DeepSeek REACT

> Okay, just saw new Spider-Man. Down the line I want to see Jean Grey Against Scarlet Witch

**Human reading:** The main point is a wish for a future Jean Grey versus Scarlet Witch story in the wider Marvel Universe.

**Computer reading:** The model appears to focus on “just saw new Spider-Man” as an immediate reaction.


### P0012 — human CHAR / DeepSeek HUM

> I think everyone loves Spider-man because he’s so relatable. I mean what teenage nerd hasn’t gone out with Kirsten Dunst, Emma Stone and Zendaya. You see, relatable.

**Human reading:** The punchline targets Spider-Man’s portrayed romantic relationships.

**Computer reading:** The model treats the sarcastic reversal as the post’s main purpose.

### P0316 — human CHAR / DeepSeek HUM

> The most unbelievable and jarring part of Spider Man: Brand New Day is omega dork Ned has discord but is only in like 3 servers. Like okay...

**Human reading:** The comment focuses on a specific character (Ned) in the movie.

**Computer reading:** The model reads the Discord-server detail as the joke itself.

### P0007 — human NAR / DeepSeek HUM

> One thing that I cannot stop thinking about in Spider-Man: Brand New Day is that Peter orders Little Caesars instead of getting some pie from any other of the thousands of pizza places in New York City? Is Little Caesars the preferred pizza of NYC?

**Human reading:** The human coder treats Peter’s pizza order as a specific scene/story detail.

**Computer reading:** The model treats the exaggerated New York pizza question as the joke.

Across the examples above, disagreements often arise because posts naturally combine several topics. A post may mix moviegoing, an overall evaluation, a story or character observation, humor, and franchise expectations. Since the coding scheme requires one category, human coders may focus on the post’s broader purpose while DeepSeek may focus on particular words or phrases. Choosing one label from these overlapping cues can be difficult even when everyone uses the same codebook. 

