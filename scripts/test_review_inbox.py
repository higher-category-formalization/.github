import unittest

import review_inbox as inbox


URL = inbox.audit.HUB + "/issues/1805"
COMMENT = URL + "#issuecomment-12"
H = "Jacob Lurie · IAS edition of April 9, 2017 (printed page numbers) · 1 preliminary report\n"
LINE = f"| [#1805]({URL}) | Prop. 2.4.1.8<br>IAS p. 118 | Statement | — | — |\n"
STAMP = "2026-12-23T00:00:00Z"


def checked(outcome="supported", comment=COMMENT):
    return LINE.replace("— | —", f"[Human · {outcome}]({comment}) | —")


def item(url, body="", edited=None):
    return {"url": url, "createdAt": STAMP, "lastEditedAt": edited, "body": body}


def page(replies, total, more=False, private=False):
    thread = item(URL)
    thread["comments"] = dict(totalCount=total, nodes=replies,
                              pageInfo=dict(hasNextPage=more, endCursor="next" if more else None))
    return dict(data=dict(repository=dict(isPrivate=private, t0=thread)))


def output(line, replies, revisions=(), fresh=None, prior=None):
    register = ({("Findings", "1805"), ("Book", "1.2.3.4")}, fresh or {}, prior or {})
    return inbox.render("a"*40, inbox.guide_rows(H + line), revisions, register,
                        [(URL, reply) for reply in replies])


class Triage(unittest.TestCase):
    def test_no_disposition_or_name_from_possible_reply(self):
        message = item(COMMENT, "Human source check\nVerdict: supported\nCredit: DO_NOT_COPY")
        result = output(LINE, [message])
        self.assertIn("Possible replies to process (1)", result)
        self.assertIn(COMMENT, result)
        self.assertNotIn("DO_NOT_COPY", result)
        self.assertIn("**0 / 1**", result)
        self.assertIn("Findings · 0/20 fresh", result)

    def test_linked_reply_and_prior_excluded_from_candidates(self):
        message = item(COMMENT, "Source check against the IAS PDF")
        for result in (output(checked(), [message]), output(LINE, [message],
                       prior={("Findings", "1805"): ("supported", COMMENT)})):
            self.assertIn("Possible replies to process (0)", result)
            self.assertIn("Findings · 0/20 fresh", result)
        second = item(COMMENT+"4", "Verdict (choose one): disputed")
        self.assertIn("Possible replies to process (1)", output(checked(), [message, second]))

    def test_low_signal_replies_stay_visible(self):
        text = "/in-review\nIndependent statement-fidelity review\nVERDICT: PASS\nsource check complete"
        result = output(LINE, [item(COMMENT, text)])
        self.assertIn("Possible replies to process (0)", result)
        self.assertIn("Other unlinked replies (1)", result)
        self.assertIn(COMMENT, result)

    def test_changed_wording_uses_same_evidence_even_across_merges(self):
        def versions(line):
            return [("b"*40, inbox.guide_rows(line, historical=True)), ("c"*40, {})]
        original = checked().replace("Statement", "[Statement](#old)")
        new = checked().replace("Statement", "[Statement](lean.md)")
        msg = item(COMMENT)
        self.assertNotIn("[earlier wording]", output(new, [msg], versions(original)))
        changed = checked().replace("Statement", "Different statement")
        self.assertIn("[earlier wording]", output(changed, [msg], versions(original)))
        old = checked(comment=COMMENT+"1")
        self.assertNotIn("[earlier wording]", output(changed, [msg], versions(old)))

    def test_rechecks_preserve_disputes(self):
        result = output(checked("disputed"), [item(URL, edited="2026-12-24T00:00:00Z"),
                                               item(COMMENT, edited=STAMP)])
        self.assertIn("issue edited after", result)
        self.assertIn("comment has been edited", result)
        self.assertIn("disputed 1", result)
        self.assertIn("linked comment unavailable", output(checked(), []))

    def test_book_marker_never_creates_a_decision(self):
        result = output(LINE, [item(COMMENT, "HCFBookCheck 1.2.3.4\nmatches")])
        self.assertIn("Book marker · 1.2.3.4", result)
        self.assertIn("Book · 0/20 fresh", result)
        self.assertNotIn("Book marker · 1.2.3.4", output(LINE, [item(COMMENT, "HCFBookCheck 1.2.3.45")]))

    def test_pagination_and_no_request_for_authors(self):
        pages = iter([page([item(COMMENT)], 2, True), page([item(COMMENT+"4")], 2)])
        def fetch(*args):
            self.assertNotIn("author", args[-1])
            return next(pages)
        result = list(inbox.discussions({URL}, fetch))
        self.assertEqual([m["url"] for _, m in result], [URL, COMMENT, COMMENT+"4"])

    def test_incomplete_data_fail_closed(self):
        for bad in (page([], 1), page([item(COMMENT)] * 2, 2), page([], 0, private=True),
                    page([item("https://example.org/1")], 1)):
            with self.assertRaises(ValueError):
                list(inbox.discussions({URL}, lambda *args: bad))
        with self.assertRaises(ValueError):
            inbox.book_threads(lambda _: {"incomplete_results": True})
        for text in (H, H + LINE * 2, H + checked().replace(") | Prop.", ")<br>*Auto* | Prop.")):
            with self.assertRaises(ValueError):
                inbox.guide_rows(text)

    def test_marker_search_includes_pr_conversations(self):
        pr = inbox.audit.ORG + "higher-topos-theory/pull/2"
        def fetch(path):
            url = pr if "is%3Apr" in path else URL
            return dict(total_count=1, incomplete_results=False, items=[{"html_url": url}])
        self.assertEqual(inbox.book_threads(fetch), {URL, pr})


class AllGuideReview(unittest.TestCase):
    def test_other_guide_and_consent_link(self):
        extra = COMMENT+"5"
        line = checked().replace(" | — |", f" | [Reader]({extra}) |")
        rows = inbox.guide_rows("1 preliminary report\n" + line, slug="lean-rzk-bridge")
        self.assertIn(extra, rows[URL].links)
        result = inbox.render("a"*40, rows, [], (set(), {}, {}),
                              [(URL, item(extra, "Human source check"))])
        self.assertIn("lean-rzk-bridge.md", result)
        self.assertIn("Possible replies to process (0)", result)
        self.assertIn("**1 / 1**", result)
        self.assertNotIn("Reader]", result)

    def test_history_handles_extra_book_columns(self):
        row = checked().replace("Prop. 2.4.1.8<br>IAS p. 118", "2026-07-30 | Prop. 1.2.3 | 118")
        old = inbox.guide_rows(row, historical=True)[URL]
        self.assertIn("2026-07-30 · p. 118", old.claim[0])
        with self.assertRaises(ValueError):
            inbox.guide_rows("2 preliminary reports\n"+LINE, slug="lean-htt")

    def test_all_real_routes_are_read(self):
        rows = inbox.all_guides()
        self.assertEqual({r.slug for r in rows.values()},
                         set(inbox.findings.SOURCES) | set(inbox.findings.IMPLEMENTATIONS))

    def test_ha_reply_and_edition_link(self):
        self.assertTrue(inbox.REVIEW.search("I checked HA 2.3.1.7"))
        self.assertTrue(inbox.REVIEW.search("I read Higher Algebra, page 245"))
        self.assertFalse(inbox.REVIEW.search("I checked handlers"))
        edition = "[Author PDF, 2017-09-18](https://example.org/HA.pdf#page=245)"
        old = checked().replace("Prop. 2.4.1.8<br>IAS p. 118", f"{edition} | Cor. 2.3.1.7 | 245")
        new = checked().replace("Prop. 2.4.1.8<br>IAS p. 118", f"Cor. 2.3.1.7<br>{edition} · p. 245")
        row = inbox.guide_rows("1 preliminary report\n" + new, slug="ha")[URL]
        self.assertEqual(row.claim, inbox.guide_rows(old, historical=True)[URL].claim)
