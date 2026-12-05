# Spider-Man: Brand New Day: Bluesky Post Codebook

## Scope

Every post gets a relevance\_check (relevant or irrelevant) and, if relevant, one topic\_code from the eight categories below. The unit is a single Bluesky post, judged on its own text. Do not open links, threads or replies.

- **Code what the post is mainly doing.** Ask "why did this person post this?" and pick the code that answers it.
- **More than one code is allowed during open coding.** If a post fits several codes, list them (e.g. `REACT / FANDOM`) so the team can see where the typology is unclear. For the final annotation of the 500, each post gets one code (project requirement); use the tie-breaking rules below.
- **Language:** posts not in English are irrelevant; leave topic\_code blank (e.g. P0182 is in Spanish). The project brief requires English posts only.
- **Film references:** "the new Spider-Man", "BND", "Brand New Day", "Spider-Man 4" and "the new Spidey movie" all count as references to the film.

The definitions below were refined using the team's manual annotations. Example post IDs refer to the current annotation files in `data/processed/annotation/`.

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

Assign one category to each relevant post. Code the post's main point, not every subject it mentions. A positive or negative opinion can occur in any category; sentiment alone does not determine the code.

| Code | Topic |
| --- | --- |
| REACT | Overall verdict or recommendation |
| BIZ | Box office, distribution, marketing, and industry decisions |
| THEATER | Moviegoing, viewing experience, and film craft |
| NAR | Narrative, themes, and adaptation |
| FANDOM | Franchise, fandom, and fan activity |
| CHAR | Characters, performances, and casting |
| CULT | Cultural, social, and political discourse |
| HUM | Humor and sarcastic twists |

### REACT: Overall verdict or recommendation

Use for a broad positive, negative, or mixed judgment or recommendation when no single aspect is the focus. Includes superlative rankings and verdicts that mention several aspects briefly without developing any one of them.

- **Example:** P0044: “my fav mcu spiderman movie ... giving me what i wanted for so long”
- **Not REACT:** If the post's main point is a specific story element, performance, business issue, viewing experience, or social argument, use that category instead. A franchise wish or fan comparison belongs in FANDOM when it is about the franchise rather than a verdict on this film.
- **Edge case:** A comparison with earlier films is REACT if it mainly delivers a verdict on this film; it is FANDOM if the point is franchise rankings, expectations, or future direction.

### BIZ: Box office, distribution, marketing, and industry decisions

Use for commercial performance and the business or institutional decisions around the film: grosses, budgets, opening performance, censorship, distribution, advertising, product placement, studio strategy, and remake or sequel strategy.

- **Example:** P0068: “Spider-Man: Brand New Day in second place after grossing $927 million, just behind Avengers: Endgame.”
- **Not BIZ:** A post about how the film looks or sounds, or about the experience of watching it, belongs in THEATER. If box-office evidence supports a broader culture-war claim, use CULT.
- **Edge case:** A complaint about a product placement or marketing campaign is BIZ; a complaint about a story choice is NAR.

### THEATER: Moviegoing, viewing experience, and film craft

Use for the experience of seeing or planning to see the film, including showtimes, ticket or seat issues, screens and formats, theater conditions, and audience behavior at a screening. Also use for craft and presentation: visuals, cinematography, editing, sound, music, effects, action, runtime, design, and the film's feel in IMAX, 4DX, or another format.

- **Example:** P0008: the poster describes watching the film in 4DX 3D, finding the effects fun but sometimes annoying.
- **Not THEATER:** Commercial or studio questions belong in BIZ. Plot structure and story pacing belong in NAR; editing or the rhythm of the filmmaking belongs in THEATER.
- **Edge case:** “Saw it in IMAX and loved it” is REACT if the format is only incidental to a general verdict; it is THEATER if the post discusses the format or viewing experience.

### NAR: Narrative, themes, and adaptation

Use for plot, story structure, pacing, ending, themes, source material, mythology, adaptation choices, and the film's message. This includes discussion or criticism of specific scenes and story logic, and cast or crew comments about the film's meaning.

- **Example:** P0158: “Peter only left the spider inhibitor at Damage Control. Jean destroyed the universal inhibitor.”
- **Not NAR:** A post centered on one character's portrayal or arc belongs in CHAR. Fan theories, comic-book lore, and franchise connections belong in FANDOM. A real-world judgment of the film's values or social implications belongs in CULT.
- **Edge case:** Story pacing is NAR; editing choices or a complaint that the action feels rushed because of the cutting is THEATER.

### FANDOM: Franchise, fandom, and fan activity

Use for fan theories, comic-book lore, connections to other franchises, fan art and other fan activity, merchandise, audience/fandom reactions, franchise comparisons, expectations, and wishes for the franchise's future.

- **Example:** P0477: the poster wants a “Mouse Trap”-style board game set in the Punisher's hideout after watching the film.
- **Not FANDOM:** A verdict that ranks this film is REACT. A serious discussion of an actual scene or theme is NAR. A joke is HUM when the humor itself is the main point; use FANDOM when the joke mainly expresses fan lore, franchise speculation, or fan activity.
- **Edge case:** A comparison is FANDOM when it is mainly about franchise history or expectations, but REACT when it ends in a judgment of this film.

### CHAR: Characters, performances, and casting

Use when the main focus is a character's portrayal, personality, development or arc; acting; chemistry; casting; or a specific relationship between characters.

- **Example:** P0004: Peter Parker's shift from being “Iron Man Jnr.” to becoming an independent Spider-Man.
- **Not CHAR:** A brief performance mention within a general verdict is REACT. A story event or theme is NAR unless the post focuses on a character's portrayal or development. Casting discussed as a social or political issue is CULT.
- **Edge case:** If a post follows one character's choices or development, use CHAR; if it explains what those events mean for the story as a whole, use NAR.

### CULT: Cultural, social, and political discourse

Use for political or religious readings, representation, identity, culture-war arguments, broader social claims prompted by the film, and judgments of the real-world values or ethics reflected in the film.

- **Example:** P0128: “You just can't do X-Men stories without trans people,” arguing for transgender representation in the franchise.
- **Not CULT:** Describing or interpreting a message within the story, without making a real-world social or ethical claim, is NAR. Discussion of a character's performance or casting without a broader social argument is CHAR.
- **Edge case:** A post about what the film says regarding society or ethics is CULT when it evaluates that message against real-world values; a post explaining the story's message without that judgment is NAR.

### HUM: Humor and sarcastic twists

Use when the main point is to make the reader laugh through a joke, parody, meme, absurd or invented scenario, or sarcastic twist.

- **Example:** P0050: “he catches thieves just like flies (eats them),” an absurd literal twist on the phrase.
- **Not HUM:** If humor is incidental and the post's main point is a fan theory, franchise reference, or fan activity, use FANDOM. If the joke's point is a character's traits or relationship, use CHAR.
- **Edge case:** Code the target of the joke when it is clear; use HUM when the comic turn itself is what the post is mainly offering.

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
   5. THEATER
   6. FANDOM
   7. BIZ
   8. REACT
5. **Flag it.** If you're still unsure, pick your best code and write "?" plus a few words in a notes column. Discuss flagged posts as a team.

The order runs from specific readings of the film to general ones, so REACT, the catch-all, loses every tie. Steps 1 to 3 come first. For example, P0084 mentions IMAX, but its main point is the change in screening plans, so it is THEATER.

**Common collisions**

| Collision | Winner | Why | Example |
| --- | --- | --- | --- |
| FANDOM vs REACT | FANDOM if the point is franchise expectations or fan activity; REACT if it is a verdict on this film | Franchise wishes are not film reviews | P0116 vs P0052 |
| FANDOM vs NAR | FANDOM for fan concepts, lore, and franchise speculation; NAR for the film's actual story | Fan-created ideas differ from story analysis | P0477 vs P0158 |
| NAR vs CULT | NAR for the film's story or message; CULT for a real-world social or ethical claim | Film-internal meaning differs from real-world evaluation | P0158 vs P0436 |
| NAR vs CHAR | CHAR for one character's portrayal or arc; NAR for plot events and themes | Character focus differs from story focus | P0004 vs P0158 |
| CHAR vs REACT | CHAR for a developed character point; REACT for a broad verdict | A specific character arc is more than a passing detail | P0004 vs P0044 |
| HUM vs FANDOM / CHAR | HUM when the comic turn is the main point; FANDOM or CHAR when humor is incidental to the fan or character point | Code what the joke is mainly doing | P0064 |
| THEATER vs BIZ | THEATER for viewing conditions, format, or craft; BIZ for commercial performance or industry decisions | Viewing experience differs from industry analysis | P0008 vs P0068 |
| BIZ vs CULT | CULT if the money is evidence for a culture-war point | Main-focus test | P0386 |
| BIZ vs CHAR | BIZ if the numbers are the point, even with actor praise | Removal test | P0154 |

**When coders disagree:** each coder codes alone first. Afterward, compare and talk through each disagreement using the steps above. If the codebook didn't cover the case, add it as a new edge case so the next round is consistent.

## Quick reference

First apply the main-focus test, then use these distinctions:

1. Not about the film, not in English, or self-promotion? → irrelevant (no code)
2. Is the comic turn itself the main point? → **HUM**
3. A real-world social, political, or ethical argument? → **CULT**
4. The actual story, a scene, or the film's message? → **NAR**
5. One character's portrayal, performance, or relationship? → **CHAR**
6. Viewing plans/experience, theater conditions, format, or craft? → **THEATER**
7. Franchise lore, fan activity, or franchise expectations? → **FANDOM**
8. Box office, marketing, distribution, or industry decisions? → **BIZ**
9. Otherwise, an overall verdict or recommendation → **REACT**

Use the main-focus test before the list: a post that mentions a scene in passing inside a verdict can still be REACT.

## Change log

| Version | Changes | Evidence |
| --- | --- | --- |
| v2 | Kept all seven codes (REACT, BIZ, NAR, FANDOM, CHAR, CULT, CRAFT) and sharpened their definitions: REACT now covers superlative rankings of this film, comparisons with earlier entries that end in a verdict, and verdicts naming several aspects in passing; NAR adds specific scene and story details and the film's message, including cast quotes about it; CHAR excludes one-line performance praise inside a verdict and includes jokes whose point is a character; CRAFT is limited to how the film looks or sounds in a premium format; BIZ is renamed "Box office, exhibition, and moviegoing" and adds showtimes, screen swaps, seats, and plans or struggles to see the film; FANDOM adds jokes, parody, invented scenes, comic-book lore and connections to other franchises, and wishes for the franchise; CULT adds judgments of the values or ethics of what the film shows and keeps culture-war posts that cite box office as evidence. Relevance: self-promotion, link-only and non-English posts are irrelevant and get no topic\_code. Proposed codes TANG, COMPARE and CRITIQUE were not adopted. | Calibration round: 3 coders independently coded the same 30 posts. Relevance: unanimous on 22/30. Topics (22 posts all marked relevant): 9 unanimous, 11 two-to-one, 2 three-way splits; Fleiss' κ = 0.49. After discussion: 25 relevant, 5 irrelevant; REACT 8, BIZ 7, FANDOM 4, NAR 2, CHAR 2, CULT 2, CRAFT 0. |
