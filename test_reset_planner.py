import unittest
from datetime import datetime

import reset_planner as planner


def utc(s):
    return int(datetime.fromisoformat(s + "+00:00").timestamp())


def block(posted, text, author="thsottiaux"):
    post = (posted * 1000 - 1288834974657) << 22
    return (f"**Time**: example\n**Content**: {text}\n"
            f"**Link**: https://x.com/{author}/status/{post}\n")


class ResetPlannerTests(unittest.TestCase):
    posted = utc("2026-12-25T22:49")
    deadline = utc("2026-12-27T00:00")
    header = "# Latest Scan\n"

    def test_relative_day_uses_post_time(self):
        text = "First one done. Second reset landing tomorrow by 4pm PST."
        feed = self.header + block(self.posted, text)
        notice = planner.parse_feed(feed, utc("2026-12-26T10:00"))
        self.assertEqual(notice[1], self.deadline)
        self.assertEqual(planner.target(notice, 6, self.posted, (50, self.deadline + 3600, False)),
                         utc("2026-12-26T18:00"))
        self.assertIsNone(planner.parse_feed(feed, self.deadline))

    def test_clocks_and_intervals(self):
        for text, expected in [
                ("Reset before 4:30 PM PDT today", utc("2026-12-25T23:30")),
                ("Reset by 12am UTC tomorrow", utc("2026-12-26T00:00")),
                ("Reset at 12pm GMT tomorrow", utc("2026-12-26T12:00")),
                ("Reset within the next 2 hours", self.posted + 7200),
                ("Reset in 30 minutes", self.posted + 1800)]:
            with self.subTest(text=text):
                self.assertEqual(planner.parse_deadline(text, self.posted), expected)

    def test_skip_ambiguous_announcements(self):
        for text in ("Reset done.", "Maybe a reset in 2 hours", "No reset by 4pm PST",
                     "Reset before 4pm", "Reset by 1pm PST today", "Reset at 9pm PST?",
                     "Reset in 0 hours", "Reset in 24 hours for Plus only", "Reset within 72 hours"):
            with self.subTest(text=text):
                self.assertIsNone(planner.parse_deadline(text, self.posted))

    def test_skip_quotes_other_authors_and_future_posts(self):
        feed = (self.header + block(self.posted, "Today\n(quoting: Reset in 1 hour)")
                + block(self.posted, "Reset in 1 hour", "someone")
                + block(self.posted + 60, "Reset in 1 hour"))
        self.assertIsNone(planner.parse_feed(feed, self.posted))
        with self.assertRaises(ValueError):
            planner.parse_feed("<html>error</html>", self.posted)

    def test_newest_matching_post_wins(self):
        feed = (self.header + block(self.posted, "Reset in 2 hours").replace("Content", "His words")
                + block(self.posted - 60, "Reset in 3 hours"))
        self.assertEqual(planner.parse_feed(feed, self.posted)[1], self.posted + 7200)

    def test_unusable_forecast(self):
        notice = ["", self.deadline]
        for week in (None, (0, self.deadline + 30, False), (10, self.deadline - 30, False)):
            self.assertIsNone(planner.target(notice, 6, self.posted, week))
        self.assertIsNone(planner.target(notice, 6, self.deadline, (40, self.deadline + 30, False)))
        self.assertFalse(planner.valid_notice(["https://example.org", self.deadline]))
        self.assertFalse(planner.valid_notice(["", "bad"]))
        self.assertTrue(planner.valid_notice(notice))


if __name__ == "__main__":
    unittest.main()
