import unittest

from scripts.build_movie_dataset import build_pool, non_substantive_reason, relevant_rule


def row(text="", title="", description=""):
    return {"post_text": text, "embedded_title": title, "embedded_description": description}


def raw_post(uri, text, when, author="did:plc:a", langs=("en",)):
    return {"uri": f"at://{author}/app.bsky.feed.post/{uri}",
            "author": {"handle": "x.bsky.social"},
            "record": {"text": text, "langs": list(langs), "created_at": when}}


# FIX 1: the same relevance logic for every film
class OdysseyRules(unittest.TestCase):
    def test_film_posts_qualify(self):
        for text in ["Christopher Nolan's The Odyssey trailer looks incredible.",
                     "Just saw The Odyssey in IMAX 70mm",
                     "I watched The Odyssey and hated the pacing.",
                     "The Odyssey (2026) is a contender for my favourite",
                     # real posts from the v1 sample that a first draft of the rules missed
                     "Really enjoyed The Odyssey. Lots of really great performances.",
                     "Yeah, I watched the the Odyssey",
                     "can someone who's seen “The Odyssey” tell me how gory it is?",
                     "The films that the haters of The Odyssey loved were Minecraft"]:
            self.assertTrue(relevant_rule("the_odyssey", row(text)), text)

    def test_non_film_odysseys_rejected(self):
        for text in ["My odyssey through Greece was unforgettable.",
                     "I had to translate Book 21 of The Odyssey for Greek class.",
                     "2001: A Space Odyssey is a great movie",
                     "Our Honda Odyssey finally died",
                     "The Odyssey is great"]:  # opinion words alone are no longer evidence
            self.assertEqual(relevant_rule("the_odyssey", row(text)), "", text)


class SpiderManRules(unittest.TestCase):
    def test_film_posts_qualify(self):
        for text in ["Spider-Man: Brand New Day was so good.",
                     "The new Spider-Man was amazing",
                     "Spider-Man was great, Sadie Sink stole it",
                     "Spidey opening weekend box office is wild",
                     "#SpiderManBrandNewDay",
                     "Like most of the world, saw Spider-Man over the weekend. I have thoughts."]:
            self.assertTrue(relevant_rule("spider_man_brand_new_day", row(text)), text)

    def test_other_spider_man_media_rejected(self):
        for text in ["I hope today is a brand new day.",
                     "Spider-Man 2 on PS5 is the best video game",
                     "Across the Spider-Verse is the best Spider-Man movie, review here",
                     "Happy Spider-Man Day everyone!"]:
            self.assertEqual(relevant_rule("spider_man_brand_new_day", row(text)), "", text)


class MoanaRules(unittest.TestCase):
    def test_film_posts_qualify(self):
        for text in ["Catherine Laga'aia stars as Moana in the live-action remake.",
                     "The Moana 2026 trailer looks great.",
                     "Moana tickets were half price, the theater was empty",
                     "the live action moana was better than expected",
                     "the new “Moana” barely justifies its own existence",
                     "Moana is a waste of time. Disney's never-ending bad remakes."]:
            self.assertTrue(relevant_rule("moana_live_action", row(text)), text)

    def test_animated_moana_rejected(self):
        for text in ["I watched Moana again with my family.",
                     "Moana is the best Disney movie",
                     "My kids watch Moana every single day"]:
            self.assertEqual(relevant_rule("moana_live_action", row(text)), "", text)


# FIX 2: screening happens on the whole pool, with the feed regex fixed
class PoolScreening(unittest.TestCase):
    def test_feed_attribution_without_colon_is_flagged(self):  # the v1 bug
        self.assertEqual(non_substantive_reason(
            {"post_text": 'Feed: "6abc RSS Feed"\nPublished on Saturday, July 11, 2026'}),
            "feed_attribution_only")
        self.assertEqual(non_substantive_reason({"post_text": 'Feed: "Variety"\nBy: Staff on Friday'}),
                         "feed_attribution_only")
        self.assertEqual(non_substantive_reason(
            {"post_text": "Feed: Variety\nThe movie's visuals were fantastic."}), "")

    def test_bare_link_is_flagged(self):
        self.assertEqual(non_substantive_reason({"post_text": "www.example.com/review"}), "bare_link_only")
        self.assertEqual(non_substantive_reason({"post_text": "I went to see the movie and loved it."}), "")

    def test_junk_is_removed_before_counting(self):
        posts = [
            raw_post("1", "Just saw The Odyssey in IMAX", "2026-07-17T10:00:00.000Z"),
            raw_post("2", "The Odyssey tickets sold out", "2026-07-18T10:00:00.000Z"),
            raw_post("3", 'Feed: "Comic Book Movie"\nPublished on Friday, July 17, 2026',
                     "2026-07-17T05:00:00.000Z"),
            raw_post("4", "www.example.com/the-odyssey-review", "2026-07-17T06:00:00.000Z"),
            raw_post("5", "Saw The Odyssey", "2026-07-30T05:00:00.000Z"),  # outside window
            raw_post("6", "Vi The Odyssey no cinema", "2026-07-17T05:00:00.000Z", langs=("pt",)),
            raw_post("7", "My odyssey through Greece was unforgettable", "2026-07-19T05:00:00.000Z"),
        ]
        stats, qualified = build_pool("the_odyssey", posts)
        self.assertEqual(stats["rule_qualified_posts"], 2)  # the coverage count
        removed = stats["removed_by_reason"]
        self.assertEqual(removed["feed_attribution_only"], 1)
        self.assertEqual(removed["bare_link_only"], 1)
        self.assertEqual(removed["outside_window"], 1)
        self.assertEqual(removed["not_tagged_english"], 1)
        self.assertEqual(removed["failed_relevance_rule"], 1)


if __name__ == "__main__":
    unittest.main()
