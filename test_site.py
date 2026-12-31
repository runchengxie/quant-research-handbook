"""Offline publication checks, independent of the optional quantitative stack."""
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
import re
import unittest
from urllib.parse import urlsplit

from build import ROOT, build


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.ids, self.links = [], []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        for attr, value in attrs:
            if attr == 'id':
                self.ids.append(value)
            elif attr in ('href', 'src'):
                self.links.append(urlsplit(value))


class Handbook(unittest.TestCase):
    def test_rebuild(self):
        with TemporaryDirectory() as directory:
            build(Path(directory))
            for f in Path(directory).iterdir():
                self.assertEqual(f.read_bytes(), (ROOT / 'docs' / f.name).read_bytes(), f.name)

    def test_links(self):
        pages = {f.name: Page(f.read_text()) for f in (ROOT / 'docs').glob('*.html')}
        self.assertEqual(len(pages), 6)
        for name, page in pages.items():
            self.assertEqual(len(page.ids), len(set(page.ids)), name)
            for link in page.links:
                if link.scheme:
                    self.assertEqual(link.scheme, 'https')
                    continue
                dest = Path(link.path).name or name
                self.assertTrue((ROOT / 'docs' / dest).is_file(), dest)
                if link.fragment:
                    self.assertIn(link.fragment, pages[dest].ids)

    def test_theme_control(self):
        for path in (ROOT / 'docs').glob('*.html'):
            source = path.read_text()
            page = Page(source)
            self.assertEqual(page.ids.count('theme-toggle'), 1, path.name)
            self.assertEqual(sum(Path(link.path).name == 'theme.js' for link in page.links), 1)
            self.assertLess(source.index('theme.js'), source.index('<header'), path.name)

    def test_glossary(self):
        ids = [line.split('\t')[0] for f in sorted((ROOT / 'terms').glob('*.tsv'))
               for line in f.read_text().splitlines() if line.strip()]
        self.assertTrue(all(re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*', key) for key in ids))
        self.assertTrue(set('ic rank-ic rank-icir dsr psr pbo cpcv ir sharpe pit hac'.split()) <= set(ids))
        for path in (ROOT / 'docs').glob('glossary*.html'):
            self.assertEqual(re.findall(r'id="([\w-]+)" class="entry"', path.read_text()), ids)

    def test_table_and_chart(self):
        expected = ['0.724820 1 1 0.724820 1', '0.842277 0.974679 0.974679 0.842277 0.974679',
                    '1 1 NaN NaN NaN', '1 1 1 1 1', 'NaN NaN NaN NaN NaN']
        for f in (ROOT / 'docs').glob('index*.html'):
            text = f.read_text()
            rows = text.split('<tbody>')[2].split('</tbody>')[0]
            values = [v for row in rows.split('</tr>') for v in re.findall(r'<td class="num">(.*?)</td>', row)[2:]]
            self.assertEqual(values, ['1.000000' if v == '1' else v for row in expected for v in row.split()])
            # Only the two base-case Qlib numbers are plotted. Keep all 25 results above.
            labels = re.findall(r'class="bar-value">([.0-9]+)', text)
            self.assertEqual(labels, values[:2])
            widths = re.findall(r'--v:\s*([.0-9]+)%', text)
            self.assertEqual(len(widths), 2)
            self.assertEqual(text.count('ink-fill'), 2)
            for width, value in zip(widths, labels):
                self.assertAlmostEqual(float(width), float(value)*100)
