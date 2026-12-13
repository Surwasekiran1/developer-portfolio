import unittest
from pathlib import Path
from html.parser import HTMLParser
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]
    def handle_starttag(self,tag,attrs):
        if tag=="a": self.links.append(dict(attrs).get("href"))
class SiteTests(unittest.TestCase):
    def test_assets_and_projects(self):
        self.assertTrue(Path("style.css").is_file())
        parser=Links()
        parser.feed(Path("index.html").read_text(encoding="utf-8"))
        for project in ("data-annotation-toolkit","ai-toolkit","excel-automation-toolkit"):
            self.assertIn("https://github.com/Surwasekiran1/"+project,parser.links)

    def test_interactive_assets(self):
        html=Path("index.html").read_text(encoding="utf-8")
        self.assertTrue(Path("site.js").is_file())
        for element in ('id="search"','id="prompt"','id="tokens"'):
            self.assertIn(element,html)

    def test_live_demo_links(self):
        parser=Links()
        parser.feed(Path("index.html").read_text(encoding="utf-8"))
        for project in ("data-annotation-toolkit","ai-toolkit","excel-automation-toolkit"):
            self.assertIn("https://"+project+"-ks.streamlit.app/",parser.links)

    def test_accessibility_basics(self):
        html=Path("index.html").read_text(encoding="utf-8")
        for marker in ('lang="en"','name="viewport"','for="search"','for="prompt"','aria-live="polite"'):
            self.assertIn(marker,html)
    def test_demo_buttons(self):
        html=Path("index.html").read_text(encoding="utf-8")
        self.assertEqual(html.count('class="demo"'),3)
