import hashlib
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_PDF = Path('/Users/darrenh/.t3/userdata/attachments/2ab24c59-b9de-4210-a8cb-f9043a409887-ece8181f-4aab-4063-a8b4-e8431e017ee7-pdf.pdf')

class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.tags = []; self.text = []
    def handle_starttag(self, tag, attrs): self.tags.append((tag, dict(attrs)))
    def handle_data(self, data): self.text.append(data)

class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = Page(); cls.page.feed((ROOT / 'index.html').read_text())
        cls.text = ' '.join(cls.page.text)
    def test_content_and_landmarks(self):
        for value in ['Hi, I’m Darren.', 'A new software engineer', 'About Me', 'biography', 'Incoming Software Development Engineer', 'Starting Feb 2027', 'Software Development Engineer Intern', 'May – Aug 2026', 'Amazon Web Services, Amazon Connect', 'Contact Lens', 'Stony Brook University', 'Computer Science and Applied Mathematics', 'Expected Dec 2026']:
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
    def test_pdf_identity(self):
        self.assertTrue(SOURCE_PDF.exists(), 'Original PDF is unavailable for identity verification')
        self.assertEqual(hashlib.sha256(SOURCE_PDF.read_bytes()).digest(), hashlib.sha256((ROOT / 'assets/resume.pdf').read_bytes()).digest())

if __name__ == '__main__': unittest.main()
