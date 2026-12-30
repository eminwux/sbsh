"""Offline checks of the documentation artifacts produced by MkDocs."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "build"
BASE = "https://sbsh.io/"


class Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonicals, self.descriptions, self.jsonld = [], [], []
        self.script = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonicals.append(attrs.get("href"))
        if tag == "meta" and attrs.get("name") == "description":
            self.descriptions.append(attrs.get("content"))
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self.script = []

    def handle_data(self, data):
        if self.script is not None:
            self.script.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.script is not None:
            self.jsonld.append(json.loads("".join(self.script)))
            self.script = None


class Discovery(unittest.TestCase):
    def test_artifacts_and_links(self):
        for name in ("llms.txt", "llms-full.txt", "robots.txt", "sitemap.xml"):
            self.assertTrue((SITE / name).is_file(), name)
        index = (SITE / "llms.txt").read_text()
        full = (SITE / "llms-full.txt").read_text()
        self.assertIn("Terminal-as-Code", index)
        self.assertIn("sbsh", full)
        self.assertIn(BASE + "guides/profiles/#1-default-minimal-bash-terminal", full)
        self.assertIn("```bash\ncurl -fsSL https://sbsh.io/install.sh | bash\n```", full)
        for key in ("getting-started/", "concepts/multi-attach/", "guides/profiles/", "cli/commands/", "reference/library/", "guides/comparison/"):
            self.assertIn(BASE + key, index)
        for url in re.findall(r"\]\((https://sbsh\.io/[^)]*)\)", index):
            path = urlsplit(url).path.lstrip("/")
            dest = SITE / path
            if urlsplit(url).path.endswith("/"):
                dest = dest / "index.html"
            self.assertTrue(dest.is_file(), url)
        sitemap = ET.parse(SITE / "sitemap.xml")
        urls = [e.text for e in sitemap.findall("{*}url/{*}loc")]
        self.assertIn(BASE, urls)
        self.assertIn(BASE + "getting-started/", urls)
        self.assertTrue(all(url.startswith(BASE) for url in urls))

    def test_metadata(self):
        for path in ("", "getting-started/", "concepts/multi-attach/"):
            head = Head()
            head.feed((SITE / path / "index.html").read_text())
            self.assertEqual(head.canonicals, [BASE + path])
            self.assertEqual(len(head.descriptions), 1)
            self.assertTrue(head.descriptions[0])
            self.assertTrue(head.jsonld)
            self.assertTrue(all(item.get("@context") == "https://schema.org" for item in head.jsonld))
        self.assertIn("SoftwareSourceCode", [item["@type"] for item in head_for_home()])

    def test_robots(self):
        robots = (SITE / "robots.txt").read_text()
        parser = RobotFileParser()
        parser.parse(robots.splitlines())
        for bot in ("Googlebot", "OAI-SearchBot", "GPTBot"):
            self.assertTrue(parser.can_fetch(bot, BASE + "getting-started/"))
        self.assertIn("Sitemap: " + BASE + "sitemap.xml", robots)
        self.assertNotIn("GPTBot", robots)

    def test_source_change_is_exported(self):
        source = ROOT / "docs/site/getting-started.md"
        original = source.read_bytes()
        marker = "Discovery export test marker."
        try:
            source.write_bytes(original + ("\n\n" + marker + "\n").encode())
            with tempfile.TemporaryDirectory() as tmp:
                subprocess.run([sys.executable, "-m", "mkdocs", "build", "--site-dir", tmp], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
                self.assertIn(marker, (Path(tmp) / "llms-full.txt").read_text())
        finally:
            source.write_bytes(original)


def head_for_home():
    head = Head()
    head.feed((SITE / "index.html").read_text())
    return head.jsonld


if __name__ == "__main__":
    unittest.main()
