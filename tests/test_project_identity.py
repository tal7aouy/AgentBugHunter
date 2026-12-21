"""Offline consistency checks for the repository, marketplace, and public pages."""
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree

from cbh.harness import HARNESS_KEYS
from scripts import gen_star_history as stars

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class ProjectIdentityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.marketplace = json.loads(read(".claude-plugin/marketplace.json"))
        cls.owner = cls.marketplace["name"]
        cls.profile = f"https://github.com/{cls.owner}"
        cls.repo = f"{cls.owner}/AgentBugHunter"
        cls.url = f"https://github.com/{cls.repo}"
        cls.homepage = f"https://{cls.owner}.github.io/AgentBugHunter"

    def test_publishers_and_links(self):
        publisher = {"name": self.owner, "url": self.profile}
        plugin = self.marketplace["plugins"][0]
        self.assertEqual(self.marketplace["owner"], publisher)
        self.assertEqual(plugin["author"], publisher)
        self.assertEqual(plugin["homepage"], self.homepage)
        for path in ("plugin.json", ".claude-plugin/plugin.json", ".cursor-plugin/plugin.json"):
            with self.subTest(path=path):
                manifest = json.loads(read(path))
                self.assertEqual(manifest["author"], publisher)
                self.assertEqual(manifest["repository"], self.url)
                self.assertEqual(manifest["homepage"], self.homepage)

    def test_repository_and_pages(self):
        config = read("docs/_config.yml")
        self.assertIn(f'repository: "{self.repo}"', config)
        self.assertIn(f'url: "https://{self.owner}.github.io"', config)
        self.assertIn('baseurl: "/AgentBugHunter"', config)
        self.assertIn(f'Repository = "{self.url}"', read("pyproject.toml"))
        self.assertIn(f"* @{self.owner}", read(".github/CODEOWNERS").splitlines())
        self.assertIn(f"claude-bughunter@{self.owner}", read("README.md"))
        self.assertIn(f"github.com/{self.repo}", read("assets/banner-v2.svg"))
        self.assertEqual(stars.DEFAULT_REPO, self.repo)
        for theme in stars.THEMES:
            svg = ElementTree.parse(ROOT / f"assets/star-history-{theme}.svg")
            self.assertIn(self.repo, svg.getroot().attrib["aria-label"])

    def test_docs_link_to_this_project(self):
        # Other GitHub projects retain their own owners and credits.
        paths = [
            *ROOT.glob("*.md"),
            *ROOT.glob("docs/*.md"),
            ROOT / ".github/ISSUE_TEMPLATE/config.yml",
        ]
        for path in paths:
            with self.subTest(path=path.name):
                for slug in re.findall(r"github\.com/([\w.-]+/AgentBugHunter)\b", read(path)):
                    self.assertEqual(slug, self.repo)

    def test_homepage_harness_count(self):
        count = len(HARNESS_KEYS)
        self.assertIn(
            f'data-to="{count}">{count}</div><div class="l">Agent harnesses',
            read("docs/_layouts/home.html"),
        )


class StarHistoryTests(unittest.TestCase):
    def test_empty_chart_does_not_claim_a_count(self):
        for theme in stars.THEMES:
            chart = ElementTree.fromstring(stars.render([], theme))
            self.assertIn("when data is available", "".join(chart.itertext()))
            self.assertNotIn("as of", chart.attrib["aria-label"])

    def test_small_charts_have_distinct_dates_and_the_right_owner(self):
        for days in (1, 2, 3):
            with self.subTest(days=days):
                series = stars.build_series([f"2026-01-0{d}" for d in range(1, days + 1)])
                chart = ElementTree.fromstring(stars.render(series, "light", "example/project"))
                self.assertIn("example/project", chart.attrib["aria-label"])
                labels = [node.text for node in chart.findall("{*}text")]
                dates = [label for label in labels if label.endswith("2026")]
                self.assertEqual(len(dates), days)
                self.assertEqual(len(set(dates)), days)
                self.assertIn("1 star" if days == 1 else f"{days} stars", labels)

    @patch.object(stars.sys, "argv", ["gen_star_history.py", "example/project"])
    def test_api_error_never_overwrites_charts(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(stars.subprocess, "run") as fetch:
            chart = Path(folder) / "star-history-light.svg"
            chart.write_text("previous chart", encoding="utf-8")
            fetch.return_value.returncode = 1
            fetch.return_value.stderr = "unavailable"
            with patch.object(stars, "OUT", Path(folder)), self.assertRaisesRegex(SystemExit, "unavailable"):
                stars.main()
            self.assertEqual(chart.read_text(encoding="utf-8"), "previous chart")


if __name__ == "__main__":
    unittest.main()
