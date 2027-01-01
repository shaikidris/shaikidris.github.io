"""Static SEO regression checks; no network, publication or account actions."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from build_home import DATA, explainer_page, jsonld, registration_drift, row, palomar_records, zenodo_version
from build_sitemap import BASE, SITE, render

class SEOTests(unittest.TestCase):
    @patch("build_home.get")
    def test_unlabelled_zenodo_version_must_match_the_same_record(self, get):
        latest = {"metadata": {"version": "v4.0.2"}, "id": 34, "doi": "10.5281/zenodo.34"}
        self.assertEqual(zenodo_version("url", latest), "4.0.2")
        get.assert_not_called()
        del latest["metadata"]["version"]
        record = {"id": "34", "pids": {"doi": {"identifier": latest["doi"]}},
                  "is_published": True, "versions": {"index": 2, "is_latest": True}}
        get.return_value = record
        self.assertEqual(zenodo_version("url", latest), "2")
        for wrong in ({"id": "33"}, {"pids": {"doi": {"identifier": "10.5281/zenodo.33"}}},
                      {"versions": {"index": 2, "is_latest": False}}, {"is_published": False}):
            get.return_value = {**record, **wrong}
            with self.assertRaises(ValueError):
                zenodo_version("url", latest)

    def test_author_profiles_and_article_identity(self):
        doc = json.loads(jsonld(json.loads(DATA.read_text())))
        author = doc['mainEntity']
        self.assertEqual(author['url'], BASE)
        self.assertIn('https://www.linkedin.com/in/shaikidris/', author['sameAs'])
        self.assertIn('https://gigalean.org/@shaikidris', author['sameAs'])
        for entry in doc['hasPart']['itemListElement']:
            item = entry['item']
            self.assertEqual(item['author']['@id'], author['@id'])
            self.assertNotIn(item['url'], item.get('sameAs', []))

    def test_registered_sources_and_mission_links(self):
        data = json.loads(DATA.read_text())
        home = (SITE / 'index.html').read_text()
        records = [p for work in data['works'] for p in palomar_records(work)]
        self.assertEqual(len(records), len({p['id'] for p in records}))
        self.assertIn(f'Palomar entries</dt><dd>{len(records)}</dd>', home)
        total = sum(p['declarations'] for p in records)
        self.assertIn(f'Registered theorem listings</dt><dd>{total}</dd>', home)
        self.assertEqual(home.count(f'-{len(records)}-{total}">'), 2)
        for work in data['works']:
            with self.subTest(work=work['id']):
                section = row(work, data['author']['github'])
                for p in palomar_records(work):
                    if p.get('source_url'):
                        self.assertEqual(section.count(p['source_url']), 1)
                if work.get('prove2me'):
                    self.assertTrue(work['prove2me'].startswith('https://prove2.me/missions/'))
                    self.assertIn(work['prove2me'], section)
                    self.assertEqual(home.count(work['prove2me']), 1)

    def test_right_id_and_count_do_not_validate_wrong_commit(self):
        pal = dict(id='entry', version=2, trust='high', declarations=1,
                   source_url='https://github.com/owner/repo/tree/' + 'a' * 40)
        published = dict(id='entry', version=2, status='registered', trust={'level': 'high'},
                         formalization={'theorem_names': ['A']},
                         source={'repository': 'owner/repo', 'commit': 'a' * 40})
        work = {'repos': ['repo']}
        self.assertEqual(registration_drift(work, pal, published), [])
        published['source']['commit'] = 'b' * 40
        self.assertEqual(registration_drift(work, pal, published), ['registered source commit'])
        published['formalization']['theorem_names'].append('B')
        self.assertIn('selected declaration count', registration_drift(work, pal, published))

    def test_committed_sitemap_matches_public_pages(self):
        self.assertEqual((SITE / 'sitemap.xml').read_text(), render())

    def test_generated_explainers_are_current_and_linked_from_home(self):
        data = json.loads(DATA.read_text())
        home = (SITE / 'index.html').read_text()
        sitemap = (SITE / 'sitemap.xml').read_text()
        for work in data['works']:
            explainer = work.get('explainer', {})
            if 'headline' not in explainer:
                continue
            with self.subTest(work=work['id']):
                route = explainer['url']
                source = SITE / 'content' / 'explainers' / f"{work['id']}.html"
                public = SITE / route.strip('/') / 'index.html'
                self.assertEqual(public.read_text(), explainer_page(
                    work, data['author']['name'], source.read_text()))
                self.assertIn(f'href="{route}" data-goatcounter-click="hub-card-{work["id"]}"', home)
                self.assertIn(f'href="{route}" data-goatcounter-click="hub-explainer-{work["id"]}"', home)
                self.assertIn(f'<loc>{BASE.rstrip("/")}{route}</loc>', sitemap)

    def test_generator_rejects_missing_pdf_and_keeps_verification_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            page = root / 'index.html'
            page.write_text(f'<link rel="canonical" href="{BASE}"><meta name="citation_pdf_url" content="{BASE}paper.pdf">')
            verification = root / 'google-fixture.html'
            verification.write_text('fixture token; not a real verification credential')
            with self.assertRaisesRegex(ValueError, 'Missing public file'):
                render(root)
            (root / 'paper.pdf').touch()
            sitemap = render(root)
            self.assertIn(BASE + 'paper.pdf', sitemap)
            self.assertNotIn('google-fixture', sitemap)
            self.assertEqual(verification.read_text(), 'fixture token; not a real verification credential')

    def test_noindex_pages_are_not_listed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'index.html').write_text(f'<link rel="canonical" href="{BASE}">')
            (root / 'hidden').mkdir()
            (root / 'hidden/index.html').write_text('<meta name="robots" content="noindex, follow">')
            self.assertNotIn('/hidden/', render(root))

if __name__ == '__main__':
    unittest.main()
