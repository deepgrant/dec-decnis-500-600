"""Integration regressions against the two distributions named in SHA256SUMS."""

import hashlib
import unittest

from server import BASE, MARK, search, thread

DATA = BASE / "data"


def find(query, **filters):
    return search(DATA, {"q": query, **filters})["hits"]


def read(source, conference, topic, reply):
    result = thread(
        DATA, {"archive": source, "conf": conference, "topic": topic, "reply": reply}
    )
    return next(note for note in result["notes"] if note["uid"] == result["selected"])


class ArchiveTests(unittest.TestCase):
    def test_known_mills_entries_and_bodies(self):
        params = {"archive": "easynet", "conf": "NOTED::DECNIS", "field": "person"}
        posts = []
        for page in range(3):
            result = search(DATA, {"q": "::mills", "page": page, **params})
            posts.extend(
                h
                for h in result["hits"]
                if h["author"] in ("MARVIN::MILLS", "KRIKIT::MILLS", "HOOPY::MILLS")
            )
            if not result["more"]:
                break
        self.assertEqual(len(posts), 35)
        self.assertEqual(sum(h["has_text"] for h in posts), 8)
        day = find(
            "marvin::mills",
            **params,
            **{"from": "1997-04-10", "to": "1997-04-10", "text": "1"},
        )
        self.assertEqual([(h["topic"], h["reply"]) for h in day], [(3595, 1)])

    def test_names_phrases_and_address_mentions(self):
        results = find('"Frank J. Nagy"', archive="decuserve", field="person")
        self.assertTrue(any(h["author"] == "EISNER::NAGY" for h in results))
        for source, query in [
            ("easynet", '"Secure Connections"'),
            ("decuserve", '"DECnet/DOS"'),
        ]:
            hits = find(query, archive=source, field="body")
            self.assertTrue(hits)
            self.assertTrue(all(MARK in h["excerpt"] for h in hits))
        hits = find("EISNER::NAGY", field="body", archive="decuserve")
        self.assertTrue(any(h["author"] != "EISNER::NAGY" for h in hits))

    def test_easynet_sparse_text(self):
        self.assertIsNone(read("easynet", "38", 3158, 1)["body"])
        self.assertIn(
            "shipped secure connections", read("easynet", "38", 3595, 1)["body"].lower()
        )

    def test_native_metadata_and_continuations(self):
        n = read("decuserve", "DEC_NETWORKING", 92, 5)
        self.assertEqual(
            (n["author"], n["subject"]),
            ("EISNER::NAGY", "DECnet/DOS V2 up and running"),
        )
        self.assertEqual(
            len(read("decuserve", "SYMPOSIA_PUBLIC", 173, 2)["body"].splitlines()), 2074
        )
        self.assertEqual(
            len(read("decuserve", "ABOUT_DECUSERVE", 18, 1)["body"].splitlines()), 2099
        )

    def test_browsing_and_paging(self):
        query = {"archive": "decuserve", "conf": "DEC_NETWORKING"}
        first = search(DATA, query)
        second = search(DATA, dict(query, page=1))
        self.assertTrue(first["more"])
        self.assertTrue(second["hits"])
        self.assertFalse(
            {n["uid"] for n in first["hits"]} & {n["uid"] for n in second["hits"]}
        )
        oldest = find("DECnet", sort="oldest", **query)
        self.assertEqual(
            [n["stamp"] for n in oldest], sorted(n["stamp"] for n in oldest)
        )
        self.assertEqual(find("NO_SUCH_BYLINE_84712", field="person"), [])

    def test_published_workstations_transcript(self):
        # Entire body of the DECUServe export mirrored by VaxArchive, linked in README.
        body = read("decuserve", "WORKSTATIONS", 8, 0)["body"]
        self.assertEqual(len(body.splitlines()), 607)
        self.assertEqual(
            hashlib.sha256(body.encode()).hexdigest(),
            "53fffbe2955c68588f071286ffbcecc93a4b913acb4d93816a3cf9572395422d",
        )


if __name__ == "__main__":
    unittest.main()
