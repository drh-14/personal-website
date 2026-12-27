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
    def rendered_profile(self):
        swift = shutil.which('swift')
        if swift is None: self.fail('swift is required for rendered profile content checks')
        result = subprocess.run([swift, str(ROOT / 'tests/profile_content.swift'), str(ROOT / 'index.html')], capture_output=True, text=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_rendered_biography(self):
        expected = [
            'I’m Darren, a recent graduate of Stony Brook University, where I studied computer science and applied mathematics and statistics. During my time there, I got into software engineering through a brief involvement in web development at school and a few hackathons.',
            'Last summer, I interned at AWS on the Amazon Connect team, working on a contact center as a service. I developed an interactive chat interface for creating rules that trigger contact center actions based on events such as specific words being spoken or sentiment detected through semantic analysis.',
            'This winter, I’m returning to AWS as a full-time software engineer based in NYC, rejoining Amazon Connect. I’m interested in how AI agents can contribute to this space and how advances in AI are opening up new business challenges and solutions across different fields.',
            'Feel free to connect with me on LinkedIn or shoot me an email!',
        ]
        profile = self.rendered_profile()
        self.assertEqual(profile['hero'], 'Hi, I’m Darren')
        self.assertEqual(profile['biography'], expected)

    def test_about_fills_content_width(self):
        layout = self.rendered_profile()['layout']
        self.assertEqual(len(layout['paragraphs']), 4)
        for width in layout['paragraphs']:
            self.assertAlmostEqual(width, layout['container'])
        self.assertAlmostEqual(layout['experience'], 550)
        self.assertFalse(layout['overflow'])

    def test_rendered_completed_education(self):
        self.assertEqual(self.rendered_profile()['education'], {
            'school': 'Stony Brook University',
            'degree': 'BS in Computer Science and Applied Mathematics',
            'date': 'Dec 2026',
        })

    def test_content_and_landmarks(self):
        self.assertEqual(''.join(self.page.intro).strip(), 'A new software engineer.')
        for value in ['About Me', 'Incoming Software Development Engineer', 'Starting Feb 2027', 'Software Development Engineer Intern', 'May – Aug 2026', 'Amazon Web Services, Amazon Connect', 'Contact Lens', 'Stony Brook University', 'Computer Science and Applied Mathematics']:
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
