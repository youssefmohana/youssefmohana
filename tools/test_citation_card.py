import unittest
import xml.dom.minidom

import citation_card as card


def work(count, **years):
    return {"cited_by_count": count, "counts_by_year": [{"year": int(y[1:]), "cited_by_count": c} for y, c in years.items()]}


class CitationCard(unittest.TestCase):
    def test_adds_up_papers_and_years(self):
        data = card.metrics([work(8, y2025=2, y2026=6), work(3, y2026=3)], 2026)
        self.assertEqual((data["citations"], data["h_index"], data["papers"]), (11, 2, 2))
        self.assertEqual(data["years"], [(2025, 2), (2026, 9)])

    def test_h_index_ignores_uncited_papers(self):
        self.assertEqual(card.metrics([work(8), work(0)], 2026)["h_index"], 1)
        self.assertEqual(card.metrics([work(0)], 2026)["h_index"], 0)

    def test_new_year_starts_at_zero_and_old_years_drop_off(self):
        years = card.metrics([work(9, y2020=1, y2026=8)], 2027)["years"]
        self.assertEqual(years, [(2024, 0), (2025, 0), (2026, 8), (2027, 0)])

    def test_rejects_bad_counts(self):
        for bad in ([], [work(None)], [work(-1)], [work("<b>")]):
            with self.assertRaises(ValueError):
                card.metrics(bad, 2026)

    def test_card_is_valid_svg_even_without_citations(self):
        for works in ([work(0)], [work(1234, y2023=1, y2024=33, y2025=400, y2026=800)]):
            svg = card.render(card.metrics(works, 2026), "1 January 2026")
            xml.dom.minidom.parseString(svg.encode())
            self.assertIn("OpenAlex", svg)

    def test_updates_only_the_card_description(self):
        text = 'a <img src="assets/citations.svg" alt="old" width="100%"> <img src="b" alt="keep">'
        self.assertEqual(card.with_alt(text, "new"), text.replace("old", "new"))
        with self.assertRaises(ValueError):
            card.with_alt("no card here", "new")


if __name__ == "__main__":
    unittest.main()
