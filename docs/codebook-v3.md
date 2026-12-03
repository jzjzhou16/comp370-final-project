# Spider-Man: Brand New Day: Bluesky Post Codebook

## Scope

Every post gets a relevance\_check (relevant or irrelevant) and a topic\_code from the seven codes below. The unit is a single Bluesky post, judged on its own text. Do not open links, threads or replies.

- **Code what the post is mainly doing.** Ask "why did this person post this?" and pick the code that answers it.
- **More than one code is allowed during open coding.** If a post fits several codes, list them (e.g. `REACT / FANDOM`) so the team can see where the typology is unclear. For the final annotation of the 500, each post gets one code (project requirement); use the tie-breaking rules below.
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

## Step 2: topic codes

Assign these codes to each relevant post (more than one is allowed during open coding; see Scope). Wording added at calibration is in bold.

| Code | Topic | Calibration examples | n |
| --- | --- | --- | --- |
| REACT | Overall evaluation and recommendation | P0037, P0127, P0431, P0206, P0043 | 8 |
| BIZ | Box office, and exhibition | P0459, P0260, P0154, P0303, P0422 | 7 |
| THEATER | Moviegoing, film craft, and theater specifics | - | - |
| NAR | Narrative, themes, and adaptation | P0007, P0326 | 2 |
| FANDOM | Franchise, fandom, and fan activity | P0255, P0137, P0074, P0029 | 4 |
| CHAR | Characters, performances, and casting | P0452, P0012 | 2 |
| CULT | Cultural, social, and political discourse | P0386, P0222 | 2 |
| HUM | Humor and sarcastic twists | - | - |
### REACT: Overall evaluation and recommendation

A broad rating, general praise or criticism, or a recommendation, with no more specific aspect as the main focus. **Includes superlative rankings of this film and verdicts that name several aspects in passing.**

- **Sample:** P0037 "Just saw Brand New Day. Absolutely loved it!!" · P0431 "Best spider man movie. Hands down." · P0206 "doesn't top No Way Home for me" · P0043 (pacing, look and Tom Holland in one line)
- **Not REACT:** posts about the franchise itself (where it should go, what it should make next) → FANDOM (P0029). One aspect developed in detail → that aspect's code.
- **Edge case:** comparing this film with earlier entries is REACT when the comparison ends in a verdict on this film (P0206, "doesn't top No Way Home for me… I liked it").
- **Edge case:** "saw it in IMAX, loved it" is REACT. It becomes CRAFT only if the post says something about the format itself.

### BIZ: Box office, and exhibition

Grosses, budgets, opening performance, ticket availability, theatre attendance, censorship or distribution, marketing, studio decisions and remake strategy. **Includes showtimes, screen swaps, seats, and plans or struggles to see the film.**

- **Sample:** P0459 ($927M opening) · P0260 (biggest combined weekend) · P0154 ($350M opening) · P0168 (hits fund smaller films) · P0303 (theatre swapping IMAX Odyssey for Spider-Man) · P0422 (front-row seat) · P0446 (fitting the film into a busy week)
- **Not BIZ:** box office used as evidence in a culture-war argument → CULT (P0386). Records used to sell a service → irrelevant (P0088).
- **Edge case:** P0154 praises Holland's run, but its point is the opening number, so it's BIZ. A fan wishing the studio would make different films is FANDOM (P0029); analysis of studio strategy is BIZ.

### THEATER: Moviegoing, film craft, and theater specifics

ticket availability, theatre attendance, screen specs, film craft, visuals, cinematpggraphy, editting, sound, music, effects, action, runtime, and design, . **Includes showtimes, screen swaps, seats, feel in premium film format (IMAX or 4DX), and plans or struggles to see the film.** 

- **Not CRAFT:** "Looks like a real movie" inside a verdict → REACT (P0043).
- **Edge case:** pacing is NAR (structure), but editing that makes scenes feel rushed or chopy is CRAFT. Code by whether the post talks about the story or filmmaking.

### NAR: Narrative, themes, and adaptation

Plot, pacing, structure, ending, themes, source material, mythology, or how the film adapts earlier work. **Includes specific scene or story details and the film's message, including cast or crew quotes about it.**

- **Sample:** P0007 (why Peter orders Little Caesars) · P0326 (Holland: "You're never truly alone")
- **Not NAR:** a scene invented for a joke → FANDOM (P0255). Comic-book lore and connections to other franchises → FANDOM (P0074). Judging the values or ethics of what the film shows → CULT (P0222). One character's arc or portrayal as the focus → CHAR.
- **Edge case:** a theme stays NAR when the post describes or interprets what the film says (P0326). It becomes CULT when the post judges it against real-world values or makes a claim about society or politics (P0222). Code a cast or crew quote by what the quote is about, not by who said it.

### FANDOM: Franchise, fandom, and fan activity

Franchise comparisons, fan theories, shipping, memes, merchandise, fan expectations, or audience and fandom behaviour. **Includes jokes, parody, invented scenes, comic-book lore and connections to other franchises, and wishes for where the franchise goes.**

- **Sample:** P0255 (Tupperware-bowl scene that isn't in the film) · P0137 (fake Spider Planet tease) · P0074 (The Hand inspired The Foot in TMNT) · P0029 (wants the MCU to make more ensemble Spider-Man films)
- **Not FANDOM:** a ranking or comparison that ends in a verdict on this film → REACT (P0431, P0206). A real scene discussed seriously → NAR (P0007). A joke whose point is a character's traits or relationships → CHAR (P0012).
- **Edge case:** if you can't tell whether a post is joking, code its literal content.

### CHAR: Characters, performances, and casting

A character's portrayal or arc, acting, chemistry, casting choices, or a specific character relationship.

- **Sample:** P0452 (the Punisher as a lonely man bonding with a lonely kid) · P0012 (joke about why Spider-Man is relatable, via his love interests)
- **Not CHAR:** **one-line performance praise inside an overall verdict → REACT** (P0043). Casting as a culture-war issue → CULT (P0386). Jokes built on invented scenes → FANDOM (P0255).
- **Edge case:** if the post follows one character, it's CHAR; if it's about the story's events or meaning, it's NAR. A joke is CHAR when its point is about a character (P0012).

### CULT: Cultural, social, and political discourse

Political or religious readings, representation, identity, culture-war arguments, or broader social claims prompted by the film. **Includes judgments of the values or ethics of what the film shows. Box office cited as evidence in such an argument stays CULT.**

- **Sample:** P0386 (grifters saying the film isn't "woke" now that it's making money; hate aimed at Zendaya) · P0222 (a comment on AI taking over: Spider-Man's AI surveillance network is treated as fine, unlike Batman's)
- **Not CULT:** describing or interpreting the film's message without a real-world judgment → NAR (P0326).
- **Edge case:** a post only noting the cast's diversity is CHAR; a post arguing about what that diversity means is CULT.

### CRAFT: Film craft and spectacle

Visuals, cinematography, editing, sound, music, effects, action, runtime, or **how the film looks or sounds in a premium format such as IMAX or 4DX.**
- **Not CRAFT:** showtimes, screen availability or seats → BIZ (P0303, P0422). "Looks like a real movie" inside a verdict → REACT (P0043).

### HUM: Humor and sarcatsic breaks

- **Sample:**c
- **Not HUM**
- **Edge case:**

## Breaking ties

When a post fits more than one code, go through these steps in order and stop at the first one that settles it.

1. **Main-focus test.** What does the poster most want you to take away? Code that. Other topics are supporting material.
2. **Several-aspects rule.** If the post names two or more aspects briefly (a clause each) and none is developed, it's REACT. P0043 mentions pacing, the look and Tom Holland in one breath: REACT.
3. **Removal test.** Delete each candidate part in your head. The part whose removal leaves the post pointless is the code. In P0154, removing "$350 million" breaks the post, so it's BIZ, even though it praises Holland.
4. **Precedence order.** If it's still a genuine 50/50, the code higher on this list wins:
   1. HUM
   2. CULT
   3. NAR
   4. CHAR 
   5. FANDOM
   6. BIZ
   7. GO
   8. REACT
5. **Flag it.** If you're still unsure, pick your best code and write "?" plus a few words in a notes column. Discuss flagged posts as a team.

The order runs from specific readings of the film to general ones, so REACT, the catch-all, loses every tie. Steps 1 to 3 come first: P0303 mentions IMAX (CRAFT ranks higher) but is about when the poster can get a screen, so it's BIZ.

**Common collisions**

| Collision | Winner | Why | Example |
| --- | --- | --- | --- |
| FANDOM vs REACT | FANDOM if a joke or franchise wish is the point | "Pretty fun" before a joke is a throwaway | P0137, P0029 |
| FANDOM vs REACT (rankings, comparisons) | REACT if the ranking or comparison ends in a verdict on this film; FANDOM if the franchise's future is the subject | A comparison that judges this film is still a verdict | P0431, P0206 vs P0029 |
| FANDOM vs NAR | FANDOM if the scene is invented or the post is about comic-book lore and other franchises; NAR if it's a real story detail | Made-up scenes and lore are fan discussion; real details are discussion of the film | P0255, P0074 vs P0007 |
| NAR vs CULT | NAR if it describes or interprets what the film says; CULT if it judges it against real-world values or makes a claim about society | Film-internal vs real-world judgment | P0326 vs P0222 |
| NAR vs CHAR | CHAR if it follows one character's portrayal or arc; NAR for events and themes | Character focus beats general story | P0452 vs P0007 |
| CHAR vs FANDOM (jokes) | CHAR if the joke's point is a character; FANDOM if it's an invented scene or tease | Code what the joke is about | P0012 vs P0255 |
| CHAR vs REACT | REACT if performance praise is one clause of a verdict | Several-aspects rule | P0043 |
| CRAFT vs BIZ | CRAFT for how it looks or sounds in the format; BIZ for getting a screen or seat | Experience of the film vs logistics | P0303 |
| BIZ vs CULT | CULT if the money is evidence for a culture-war point | Main-focus test | P0386 |
| BIZ vs CHAR | BIZ if the numbers are the point, even with actor praise | Removal test | P0154 |

**When coders disagree:** each coder codes alone first. Afterward, compare and talk through each disagreement using the steps above. If the codebook didn't cover the case, add it as a new edge case so the next round is consistent.

## Quick reference

Ask in order and stop at the first "yes":

1. Not about the film, not in English, or self-promotion? → irrelevant (no code)
2. A claim about society, politics or real-world values? → **CULT**
3. About the real story, a real scene or the film's message (not a joke or invented scene)? → **NAR**
4. About one character or performance? → **CHAR**
5. About how it looks or sounds? → **CRAFT**
6. A joke, fan theory, lore or franchise wish? → **FANDOM**
7. About box office, screenings or seeing it? → **BIZ**
8. Otherwise, an overall verdict → **REACT**

P0137, for example, stops at FANDOM on row 6, even though it also says the film was "pretty fun". Use the ladder only after the main-focus test: a post that mentions a scene in passing inside a verdict is still REACT (P0043).

## Change log

| Version | Changes | Evidence |
| --- | --- | --- |
| v2 | Kept all seven codes (REACT, BIZ, NAR, FANDOM, CHAR, CULT, CRAFT) and sharpened their definitions: REACT now covers superlative rankings of this film, comparisons with earlier entries that end in a verdict, and verdicts naming several aspects in passing; NAR adds specific scene and story details and the film's message, including cast quotes about it; CHAR excludes one-line performance praise inside a verdict and includes jokes whose point is a character; CRAFT is limited to how the film looks or sounds in a premium format; BIZ is renamed "Box office, exhibition, and moviegoing" and adds showtimes, screen swaps, seats, and plans or struggles to see the film; FANDOM adds jokes, parody, invented scenes, comic-book lore and connections to other franchises, and wishes for the franchise; CULT adds judgments of the values or ethics of what the film shows and keeps culture-war posts that cite box office as evidence. Relevance: self-promotion, link-only and non-English posts are irrelevant and get no topic\_code. Proposed codes TANG, COMPARE and CRITIQUE were not adopted. | Calibration round: 3 coders independently coded the same 30 posts. Relevance: unanimous on 22/30. Topics (22 posts all marked relevant): 9 unanimous, 11 two-to-one, 2 three-way splits; Fleiss' κ = 0.49. After discussion: 25 relevant, 5 irrelevant; REACT 8, BIZ 7, FANDOM 4, NAR 2, CHAR 2, CULT 2, CRAFT 0. |
