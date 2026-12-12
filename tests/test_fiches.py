import tempfile
import unittest
from pathlib import Path
from unittest import mock

import fiches
from app import app, moodle_courses


class TestFiches(unittest.TestCase):
    def test_no_duplicate_id_nor_broken_link(self):
        self.assertEqual(fiches.check(), [])

    def test_sheet_page_shows_links_and_search_box_on_index(self):
        client = app.test_client()
        page = client.get('/cours/fiches/APIS-3.12').get_data(as_text=True)
        self.assertIn('data-pagefind-meta="id:APIS-3.12"', page)
        self.assertIn('/niveaux/maths-s1-apis-integrales?n=6', page)
        self.assertIn('/cours/fiches/APIS-3.8', page)
        self.assertEqual(client.get('/cours/fiches/NOPE-1.1').status_code, 404)

    def test_course_hub_is_public_and_lists_formulas_sheets_and_filled_courses(self):
        client = app.test_client()
        with tempfile.TemporaryDirectory() as root, mock.patch('app.DOCS_ROOT', Path(root)):
            self.assertEqual(client.get('/cours/').status_code, 200)  # no export: the hub still answers
            Path(root, 'README.md').write_text(
                '- 📖 [**Vide**](./Vide/README.md) — *2 sections, 0 pages, 0 docs, 0 QCM*\n'
                '- 📖 [**[algo] TAA [2526_X]**](./[algo] TAA/README.md) — *7 sections, 126 pages, 60 docs, 0 QCM*\n', encoding='utf-8')
            page = client.get('/cours/').get_data(as_text=True)
            self.assertEqual([c['contenu'] for c in moodle_courses()], ['126 pages, 60 docs'])
            self.assertEqual(client.get('/cours/README.md').headers['Location'], '/cours/')
        self.assertIn('href="/cours/%5Balgo%5D%20TAA/README.md"', page)
        self.assertNotIn('Vide', page)
        self.assertEqual(page.count('href="/cours/fiches/'), len(fiches.load_all()))
        self.assertIn('href="/formules#f0"', page)
        self.assertEqual(client.get('/formules').status_code, 200)  # no account needed
