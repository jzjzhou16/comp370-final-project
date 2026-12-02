# Spider-Man: Brand New Day: Bluesky Post Codebook

## Scope

Every post gets exactly two labels: a relevance\_check (relevant or irrelevant) and one topic\_code out of seven. The unit is a single Bluesky post, judged on its own text. Do not open links, threads or replies.

- **Code what the post is mainly doing.** Ask "why did this person post this?" and pick the code that answers it.
- **One code per post.** A post can touch several topics, but it gets only one code. Use the tie-breaking rules below.
- **Language:** posts not in English are irrelevant; leave topic\_code blank (e.g. P0182 is in Spanish). The project brief requires English posts only.
- **Film references:** "the new Spider-Man", "BND", "Brand New Day", "Spider-Man 4" and "the new Spidey movie" all count as references to the film.

This codebook adapts the team's seven codes to the 30-post calibration sample (calibration\_shared\_30.tsv). Post IDs below refer to that file.

## Step 1: relevance\_check

A post is **relevant** if Spider-Man: Brand New Day itself is part of what the post is about. It is **irrelevant** if the film is only a hook to get attention for something else. In the calibration sample, 25 of 30 posts are relevant.

| Label | Rule | Examples |
| --- | --- | --- |
| relevant | The film, its release, its box office, its cast in connection with it, or seeing it is a real subject of the post | P0037 "Just saw Brand New Day. Absolutely loved it!!" · P0459 $927M opening · P0303 IMAX showtimes |
| irrelevant | The film is named only to draw attention; take it out and the post's point doesn't change | P0449 (promotes Coyote vs ACME) · P0181 (promotes own stop-motion video) · P0088 (emcee self-promo) · P0322 (link to own reviews, no opinion in the post) · P0182 (not in English) |

**Edge cases**

- **Link-only promo is irrelevant.** P0322 links to the poster's BND review but says nothing about the film in the post itself. A post that promotes something and also gives an opinion of the film is relevant.
- **Generic Spider-Man posts:** if the post was clearly prompted by the release (posted that week, mentions a current cast member), mark it relevant. P0012 jokes about all Spider-Man love interests, Zendaya included: relevant.
- **Box office round-ups naming several films** are relevant if BND is one of the films being reported on (P0260, BND and The Odyssey).
- **Mentions of other films** (The Odyssey, Toy Story 5, No Way Home) don't affect relevance as long as BND is also discussed.
- **Unsure?** Ask: "Would a study of how people reacted to this film want this post?" If yes, relevant.

None of the team's codes fits self-promotion, so irrelevant posts get no topic\_code; leave the column blank.

## Tweaks to the team codebook

The team's seven codes fit 25 of the 30 posts once their definitions are sharpened. No code needs to be added or removed. Of the other 5 posts, 4 are self-promotion, which no code covers, and 1 is not in English, so all 5 are marked irrelevant.

| Code | Tweak | Why (sample posts) |
| --- | --- | --- |
| REACT | Add superlative rankings of this film and verdicts that list several aspects in passing | P0431 and P0206 rank the film but are verdicts, not franchise discussion (FANDOM); P0043 touches pacing, look and acting in one breath |
| NAR | Add specific scene or story details, comic-book lore, and the film's message, including cast quotes about it | P0007 (Little Caesars), P0074 (The Hand), P0326 (Holland on the message) had no clear home |
| CHAR | Exclude one-line performance praise inside an overall verdict (→ REACT) | P0043 "Tom actually feels like Spider-Man" |
| CRAFT | Limit format experience to how the film looks or sounds in IMAX/4DX; showtimes and screen availability go to BIZ | P0303 mentions IMAX but is about scheduling |
| BIZ | Rename to "Box office, exhibition, and moviegoing"; add showtimes, screen swaps, seats, and plans or struggles to see the film | P0303, P0422, P0446 had no home; BIZ already covered ticket availability and attendance |
| FANDOM | Spell out jokes, parody, invented scenes, and wishes for where the franchise goes | P0255, P0137, P0012, P0029 |
| CULT | Add: a culture-war post that cites box office as evidence stays CULT | P0386 |
| Relevance | Self-promotion, link-only and non-English posts → irrelevant, no topic\_code | P0449, P0181, P0088, P0322, P0182 |

CRAFT has no posts in this sample, and CHAR and CULT have one each. The team's examples come from The Odyssey and Moana, so these codes will likely fill up in the full data. Keep them.

## Step 2: topic codes

Assign exactly one of these seven codes to each relevant post. Added wording from the tweaks is in bold.

| Code | Topic | Calibration examples | n |
| --- | --- | --- | --- |
| REACT | Overall evaluation and recommendation | P0037, P0127, P0431, P0206, P0043 | 8 |
| BIZ | Box office, exhibition, and moviegoing | P0459, P0260, P0154, P0303, P0422 | 7 |
| NAR | Narrative, themes, and adaptation | P0074, P0222, P0007, P0326 | 4 |
| FANDOM | Franchise, fandom, and fan activity | P0255, P0137, P0012, P0029 | 4 |
| CHAR | Characters, performances, and casting | P0452 | 1 |
| CULT | Cultural, social, and political discourse | P0386 | 1 |
| CRAFT | Film craft and spectacle | none yet | 0 |

### REACT: Overall evaluation and recommendation

A broad rating, general praise or criticism, or a recommendation, with no more specific aspect as the main focus. **Includes superlative rankings of this film and verdicts that name several aspects in passing.**

- **Sample:** P0037 "Just saw Brand New Day. Absolutely loved it!!" · P0431 "Best spider man movie. Hands down." · P0206 "doesn't top No Way Home for me" · P0043 (pacing, look and Tom Holland in one line)
- **Not REACT:** comparing franchise entries as the subject → FANDOM. One aspect developed in detail → that aspect's code.
- **Edge case:** "saw it in IMAX, loved it" is REACT. It becomes CRAFT only if the post says something about the format itself.

### BIZ: Box office, exhibition, and moviegoing

Grosses, budgets, opening performance, ticket availability, theatre attendance, censorship or distribution, marketing, studio decisions and remake strategy. **Includes showtimes, screen swaps, seats, and plans or struggles to see the film.**

- **Sample:** P0459 ($927M opening) · P0260 (biggest combined weekend) · P0154 ($350M opening) · P0168 (hits fund smaller films) · P0303 (theatre swapping IMAX Odyssey for Spider-Man) · P0422 (front-row seat) · P0446 (fitting the film into a busy week)
- **Not BIZ:** box office used as evidence in a culture-war argument → CULT (P0386). Records used to sell a service → irrelevant (P0088).
- **Edge case:** P0154 praises Holland's run, but its point is the opening number, so it's BIZ. A fan wishing the studio would make different films is FANDOM (P0029); analysis of studio strategy is BIZ.

### NAR: Narrative, themes, and adaptation

Plot, pacing, structure, ending, themes, source material, mythology, or how the film adapts earlier work. **Includes specific scene or story details, comic-book lore, and the film's message, including cast or crew quotes about it.**

- **Sample:** P0074 (The Hand inspired The Foot in TMNT) · P0222 (AI surveillance, compared with The Dark Knight) · P0007 (why Peter orders Little Caesars) · P0326 (Holland: "You're never truly alone")
- **Not NAR:** a scene invented for a joke → FANDOM (P0255). One character's arc or portrayal as the focus → CHAR.
- **Edge case:** a theme critique stays NAR when it's about what the film says (P0222). It becomes CULT when the post makes a claim about society or politics. Code a cast or crew quote by what the quote is about, not by who said it.

### FANDOM: Franchise, fandom, and fan activity

Franchise comparisons, fan theories, shipping, memes, merchandise, fan expectations, or audience and fandom behaviour. **Includes jokes, parody, invented scenes, and wishes for where the franchise goes.**

- **Sample:** P0255 (Tupperware-bowl scene that isn't in the film) · P0137 (fake Spider Planet tease) · P0012 (joke about Peter's love interests across the films) · P0029 (wants the MCU to make more ensemble Spider-Man films)
- **Not FANDOM:** a superlative ranking of this film as a verdict → REACT (P0431). A real scene discussed seriously → NAR (P0007).
- **Edge case:** if you can't tell whether a post is joking, code its literal content.

### CHAR: Characters, performances, and casting

A character's portrayal or arc, acting, chemistry, casting choices, or a specific character relationship.

- **Sample:** P0452 (the Punisher as a lonely man bonding with a lonely kid)
- **Not CHAR:** **one-line performance praise inside an overall verdict → REACT** (P0043). Casting as a culture-war issue → CULT (P0386). Jokes about the actors across films → FANDOM (P0012).
- **Edge case:** if the post follows one character, it's CHAR; if it's about the story's events or meaning, it's NAR.

### CULT: Cultural, social, and political discourse

Political or religious readings, representation, identity, culture-war arguments, or broader social claims prompted by the film. **Box office cited as evidence in such an argument stays CULT.**

- **Sample:** P0386 (grifters saying the film isn't "woke" now that it's making money; hate aimed at Zendaya)
- **Not CULT:** a critique of the film's own theme → NAR (P0222).
- **Edge case:** a post only noting the cast's diversity is CHAR; a post arguing about what that diversity means is CULT.

### CRAFT: Film craft and spectacle

Visuals, cinematography, editing, sound, music, effects, action, runtime, or **how the film looks or sounds in a premium format such as IMAX or 4DX.**

- **Sample:** none in these 30 posts.
- **Not CRAFT:** showtimes, screen availability or seats → BIZ (P0303, P0422). "Looks like a real movie" inside a verdict → REACT (P0043).
- **Edge case:** pacing is NAR (structure), but editing that makes scenes feel rushed or choppy is CRAFT. Code by whether the post talks about the story or the filmmaking.

## Breaking ties

When a post fits more than one code, go through these steps in order and stop at the first one that settles it.

1. **Main-focus test.** What does the poster most want you to take away? Code that. Other topics are supporting material.
2. **Several-aspects rule.** If the post names two or more aspects briefly (a clause each) and none is developed, it's REACT. P0043 mentions pacing, the look and Tom Holland in one breath: REACT.
3. **Removal test.** Delete each candidate part in your head. The part whose removal leaves the post pointless is the code. In P0154, removing "$350 million" breaks the post, so it's BIZ, even though it praises Holland.
4. **Precedence order.** If it's still a genuine 50/50, the code higher on this list wins:
   1. CULT
   2. NAR
   3. CHAR
   4. CRAFT
   5. FANDOM
   6. BIZ
   7. REACT
5. **Flag it.** If you're still unsure, pick your best code and write "?" plus a few words in a notes column. Don't give a post two codes. Discuss flagged posts as a team.

The order runs from specific readings of the film to general ones, so REACT, the catch-all, loses every tie. Steps 1 to 3 come first: P0303 mentions IMAX (CRAFT ranks higher) but is about when the poster can get a screen, so it's BIZ.

**Common collisions**

| Collision | Winner | Why | Example |
| --- | --- | --- | --- |
| FANDOM vs REACT | FANDOM if a joke or franchise wish is the point | "Pretty fun" before a joke is a throwaway | P0137, P0029 |
| FANDOM vs REACT (rankings) | REACT if the ranking is a verdict on this film; FANDOM if comparing franchise entries is the subject | A superlative is still a verdict | P0431 |
| FANDOM vs NAR | FANDOM if the scene is invented; NAR if it's real | Made-up scenes are jokes; real details are discussion | P0255 vs P0007 |
| NAR vs CULT | NAR if it's about what the film says; CULT if it makes a claim about society | Film-internal vs real-world argument | P0222 vs P0386 |
| NAR vs CHAR | CHAR if it follows one character's portrayal or arc; NAR for events and themes | Character focus beats general story | P0452 vs P0074 |
| CHAR vs REACT | REACT if performance praise is one clause of a verdict | Several-aspects rule | P0043 |
| CRAFT vs BIZ | CRAFT for how it looks or sounds in the format; BIZ for getting a screen or seat | Experience of the film vs logistics | P0303 |
| BIZ vs CULT | CULT if the money is evidence for a culture-war point | Main-focus test | P0386 |
| BIZ vs CHAR | BIZ if the numbers are the point, even with actor praise | Removal test | P0154 |

**When coders disagree:** each coder codes alone first. Afterward, compare and talk through each disagreement using the steps above. If the codebook didn't cover the case, add it as a new edge case so the next round is consistent.

## Quick reference

&#91;embedded content: decision ladder · 7 codes in precedence order\]

Each "no" moves one row down. P0137, for example, stops at FANDOM on row 5, even though it also says the film was "pretty fun".

## Change log

| Version | Changes | Evidence |
| --- | --- | --- |
| v2 | Kept all seven codes (REACT, BIZ, NAR, FANDOM, CHAR, CULT, CRAFT) and sharpened their definitions: REACT now covers superlative rankings of this film and verdicts naming several aspects in passing; NAR adds specific scene and story details, comic-book lore, and the film's message, including cast quotes about it; CHAR excludes one-line performance praise inside a verdict; CRAFT is limited to how the film looks or sounds in a premium format; BIZ is renamed "Box office, exhibition, and moviegoing" and adds showtimes, screen swaps, seats, and plans or struggles to see the film; FANDOM adds jokes, parody, invented scenes, and wishes for the franchise; CULT keeps culture-war posts that cite box office as evidence. Relevance: self-promotion, link-only and non-English posts are irrelevant and get no topic\_code. Proposed codes TANG, COMPARE and CRITIQUE were not adopted. | Calibration round: 3 coders independently coded the same 30 posts. Relevance: unanimous on 22/30. Topics (22 posts all marked relevant): 9 unanimous, 11 two-to-one, 2 three-way splits; Fleiss' κ = 0.49. After discussion: 25 relevant, 5 irrelevant; REACT 8, BIZ 7, NAR 4, FANDOM 4, CHAR 1, CULT 1, CRAFT 0. |
