import hashlib
import json
import shutil
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL_PDF_SHA256 = '78a14f825e035fc4bcae104f735acec7667bca99063729eeb197097eab4243d8'

class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.tags = []; self.text = []; self.intro = []; self.in_intro = False
    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        self.tags.append((tag, attributes))
        if tag == 'p' and 'intro' in attributes.get('class', '').split(): self.in_intro = True
    def handle_endtag(self, tag):
        if tag == 'p': self.in_intro = False
    def handle_data(self, data):
        self.text.append(data)
        if self.in_intro: self.intro.append(data)

class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = Page(); cls.page.feed((ROOT / 'index.html').read_text())
        cls.text = ' '.join(cls.page.text)
    def test_content_and_landmarks(self):
        self.assertEqual(''.join(self.page.intro).strip(), 'A new software engineer.')
        for value in ['Hi, I’m Darren.', 'About Me', 'biography', 'Incoming Software Development Engineer', 'Starting Feb 2027', 'Software Development Engineer Intern', 'May – Aug 2026', 'Amazon Web Services, Amazon Connect', 'Contact Lens', 'Stony Brook University', 'Computer Science and Applied Mathematics', 'Expected Dec 2026']:
            self.assertIn(value, self.text)
        for tag in ['main', 'nav', 'header', 'footer']:
            self.assertTrue(any(t == tag for t, _ in self.page.tags), tag)
        self.assertFalse(any(t == 'section' and a.get('id') == 'resume' for t, a in self.page.tags))
    def test_links_and_accessible_controls(self):
        links = [a for t, a in self.page.tags if t == 'a']
        for href in ['mailto:darrenh1134@gmail.com', 'https://github.com/drh-14', 'https://www.linkedin.com/in/darren-hamilton-774468255/']:
            self.assertTrue(any(a.get('href') == href for a in links), href)
        for href in ['https://github.com/drh-14', 'https://www.linkedin.com/in/darren-hamilton-774468255/']:
            self.assertTrue(next(a for a in links if a.get('href') == href).get('aria-label'))
        resume = next(a for a in links if a.get('href') == 'assets/resume.pdf')
        self.assertEqual(resume.get('target'), '_blank'); self.assertIn('noopener', resume.get('rel', '')); self.assertIn('new tab', resume.get('aria-label', ''))
        self.assertTrue(any(t == 'button' and 'hidden' in a and a.get('aria-label') for t, a in self.page.tags))
    def test_contact_target_and_icon_sizes(self):
        swift = shutil.which('swift')
        if swift is None: self.fail('swift is required for computed WebKit layout checks')
        result = subprocess.run([swift, str(ROOT / 'tests/contact_layout.swift'), str(ROOT / 'index.html')], capture_output=True, text=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr)
        layouts = json.loads(result.stdout)
        self.assertEqual(len(layouts), 2)
        for sizes in layouts:
            self.assertEqual(len(sizes), 3)
            for link_width, link_height, icon_width, icon_height in sizes:
                self.assertGreaterEqual(link_width, 44)
                self.assertGreaterEqual(link_height, 44)
                self.assertAlmostEqual(icon_width, 24)
                self.assertAlmostEqual(icon_height, 24)

    def test_pdf_identity(self):
        self.assertEqual(hashlib.sha256((ROOT / 'assets/resume.pdf').read_bytes()).hexdigest(), ORIGINAL_PDF_SHA256)

if __name__ == '__main__': unittest.main()
