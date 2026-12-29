"""Offline contracts for the downloadable preview and community contributions."""
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/scholarhelm'
sys.path[:0] = [str(ROOT/'tools'), str(SKILL/'scripts')]
import build
from check_contrast import check_profile, styles
from make_slides import render
from workspace import templates


class Preview(unittest.TestCase):
    def test_documents(self):
        for name in ('README.md', 'INSTALL.md', 'CONTRIBUTING.md', 'MAINTAINERS.md', 'SECURITY.md'):
            page = (ROOT/name).read_text(encoding='utf8')
            targets = re.findall(r'\]\(([^)]+)\)|src="([^"]+)"', page)
            for md_link, image_link in targets:
                url = md_link or image_link
                if url.startswith('https://'):
                    continue
                path, _, fragment = url.partition('#')
                linked = ROOT / (path or name)
                self.assertTrue(linked.exists(), url)
                if fragment:
                    headings = re.findall(r'^#+ (.+)$', linked.read_text(encoding='utf8'), re.M)
                    anchors = [re.sub('[^a-z0-9 -]', '', s.lower()).replace(' ', '-') for s in headings]
                    self.assertIn(fragment, anchors, url)
        self.assertTrue((ROOT/'.github/pull_request_template.md').is_file())
        forms = sorted((ROOT/'.github/ISSUE_TEMPLATE').glob('[0-9]*.yml'))
        self.assertEqual(len(forms), 4)
        for form in forms:
            body = form.read_text(encoding='utf8')
            self.assertIn(body.splitlines()[0].removeprefix('name: '), (ROOT/'web/template.html').read_text(encoding='utf8'))
            self.assertIn('id: privacy', body)
            self.assertIn('required: true', body)
            self.assertIn(body.splitlines()[0].removeprefix('name: '), (ROOT/'README.md').read_text(encoding='utf8'))

    def test_feedback_examples_are_paired(self):
        rows=json.loads((ROOT/'eval/feedback.json').read_text(encoding='utf8'))
        ids={row['id'] for row in rows}
        self.assertEqual(len(ids),len(rows))
        self.assertTrue({'discovery','fit','evidence','repeat','length'}<=ids)
        for row in rows:
            self.assertEqual(set(row),{'id','label','issue','prompt','first','followup','next','control','keep'})
            self.assertTrue(all(isinstance(v,str) and v.strip() for v in row.values()))
            self.assertRegex(row['id'], r'^[a-z-]+$')
            self.assertNotEqual(row['prompt'],row['control'])
            self.assertNotEqual(row['first'],row['keep'])
            self.assertNotRegex(json.dumps(row),r'libfile_|https?://|@|/workspace/')
        self.assertIn('template=04-feedback.yml',(ROOT/'web/template.html').read_text())

    def test_source_index(self):
        data = json.loads((SKILL/'references/sources.json').read_text(encoding='utf8'))
        self.assertTrue(data)
        self.assertEqual([v['id'] for v in data], sorted({v['id'] for v in data}))
        self.assertEqual(len(data), len({v['url'] for v in data}))
        for entry in data:
            self.assertEqual(set(entry), {'id','url','name','publisher','checked'})
            self.assertRegex(entry['id'], r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
            self.assertEqual(date.fromisoformat(entry['checked']).isoformat(), entry['checked'])
            u = urlsplit(entry['url'])
            self.assertEqual(u.scheme, 'https')
            self.assertTrue(u.hostname and '.' in u.hostname)
            self.assertIsNone(u.username)
            self.assertIsNone(u.password)
            self.assertNotRegex(entry['url'], r'(?i)([?&](token|signature|access_token|key|utm_\w+)=)|\s')
            self.assertTrue(entry['publisher'].strip() and entry['name'].strip())

    def test_locale_and_output(self):
        self.assertEqual(set(templates('en')), set(templates('vi')))
        for lang, heading, missing in [('vi-VN', 'Mục tiêu học tập', 'Chưa có dữ liệu'),
                                        ('en', 'Study goal', 'Not provided')]:
            doc = render({'lang':lang, 'action':'Next'})
            self.assertIn(heading, doc)
            self.assertEqual(doc.count(missing), 5)
        self.assertIn('&lt;fake&gt;', render({'ui':{'title':'<fake>'}}))

    def test_contrast_regressions(self):
        deck = render({})
        self.assertGreaterEqual(check_profile(deck), 4.5)
        for broken in (deck.replace('#064f47', '#d9f2de'), deck.replace('#823215', '#ffd2aa'),
                       deck.replace('</style>', '.dark h3{color:#ffffff}</style>')):
            with self.assertRaises(ValueError):
                check_profile(broken)
        styles('<style>article.sh-featured h3{color:#fff}</style>')

    def test_release_zip_in_isolation(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            release = path/'assets'
            build.artifacts(release, build.build())
            with self.assertRaises(FileExistsError):
                build.artifacts(release, build.build())
            for line in (release/'SHA256SUMS.txt').read_text().splitlines():
                expected, file = line.split('  ')
                self.assertEqual(hashlib.sha256((release/file).read_bytes()).hexdigest(), expected)
            with ZipFile(release/'ScholarHelm-plugin.zip') as archive:
                self.assertIsNone(archive.testzip())
                self.assertEqual(set(archive.namelist()),set(build.BUNDLE))
                self.assertIn('skills/scholarhelm/references/sources.json', archive.namelist())
                for name in archive.namelist():
                    self.assertFalse(Path(name).is_absolute() or '..' in Path(name).parts)
                archive.extractall(path/'package')
            scripts = path/'package/skills/scholarhelm/scripts'
            for lang in ('vi','en'):
                src = path/(lang+'.json')
                dest = path/(lang+'.html')
                src.write_text(json.dumps({'lang':lang,'goal':'Synthetic test'}),encoding='utf8')
                subprocess.run([sys.executable,'-B',scripts/'make_slides.py',src,dest],
                               check=True,cwd=path,capture_output=True)
                self.assertIn('Synthetic test',dest.read_text(encoding='utf8'))
                subprocess.run([sys.executable,'-B',scripts/'workspace.py',path/lang,'--lang',lang],
                               check=True,cwd=path,capture_output=True)
                self.assertEqual((path/lang/'00-START.txt').read_text(encoding='utf8'),
                                 templates(lang)['00-START.txt'])
