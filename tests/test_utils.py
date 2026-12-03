import unittest

from aoc.utils import parse

HTML_PART_ONE = """
<html>
<body>
<main>
<article class="day-desc">
<h2>--- Day 1: Historian Hysteria ---</h2>
<p>The <em>Chief Historian</em> is always present for the big Christmas sleigh launch.</p>
<pre><code>3   4
4   3
2   5</code></pre>
</article>
</main>
</body>
</html>
"""

HTML_BOTH_PARTS = """
<html>
<body>
<main>
<article class="day-desc">
<h2>--- Day 1: Historian Hysteria ---</h2>
<p>Part one description.</p>
</article>
<article class="day-desc">
<h2 id="part2">--- Part Two ---</h2>
<p>Part two description with <code>inline code</code>.</p>
</article>
</main>
</body>
</html>
"""


class TestParsePuzzle(unittest.TestCase):
    def test_parse_puzzle_part_one(self):
        title, markdown = parse(HTML_PART_ONE)

        self.assertEqual(title, "Historian Hysteria")
        self.assertIn("## Day 1: Historian Hysteria", markdown)
        self.assertIn("*Chief Historian*", markdown)
        self.assertIn("3   4\n4   3\n2   5", markdown)
        self.assertNotIn("---", markdown)

    def test_parse_puzzle_both_parts(self):
        title, markdown = parse(HTML_BOTH_PARTS)

        self.assertEqual(title, "Historian Hysteria")
        self.assertIn("## Day 1: Historian Hysteria", markdown)
        self.assertIn("## Part Two", markdown)
        self.assertIn("`inline code`", markdown)
        self.assertIn("\n\n---\n\n", markdown)

    def test_parse_puzzle_edge_cases(self):
        cases = [
            ("", "", ""),
            ("<html><body><p>Not a puzzle page</p></body></html>", "", ""),
            (
                "<article class='day-desc'><h2>Malformed title</h2></article>",
                "Malformed title",
                "## Malformed title\n",
            ),
        ]

        for invalid_html, expected_title, expected_md in cases:
            with self.subTest(html=invalid_html):
                title, markdown = parse(invalid_html)
                self.assertEqual(title, expected_title)
                self.assertEqual(markdown, expected_md)


if __name__ == "__main__":
    unittest.main()
