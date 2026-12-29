from io import BytesIO
from pathlib import Path
from base64 import b64decode
from zipfile import ZipFile
import json
import re
import sys
import unittest

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
import build


class Release(unittest.TestCase):
    def test_embedded_packages(self):
        html=build.build().decode()
        files=re.findall('application/zip;base64,([^"]+)',html)
        self.assertEqual(len(files),3)
        self.assertEqual(b64decode(files[0]),build.package(standalone=True))
        self.assertEqual(b64decode(files[1]),build.package())
        with ZipFile(BytesIO(b64decode(files[1]))) as plugin:
            self.assertEqual(set(plugin.namelist()),set(build.BUNDLE))
            self.assertEqual(json.loads(plugin.read('plugin.json'))['name'],'scholarhelm')
            for name in plugin.namelist():
                self.assertEqual(plugin.read(name),(root/name).read_bytes())
        with ZipFile(BytesIO(b64decode(files[2]))) as kit:
            self.assertIsNone(kit.testzip())
            self.assertTrue(all(n.startswith('ScholarHelm/') and '..' not in n for n in kit.namelist()))

    def test_consent_and_scope_routes(self):
        text=(build.SKILL/'SKILL.md').read_text()
        self.assertIn('Obtain explicit scoped consent',text)
        self.assertIn('references/scope.md',text)
        self.assertIn('references/preparation.md',text)

    def test_discovery_and_recovery_in_both_formats(self):
        with ZipFile(BytesIO(build.package(standalone=True))) as skill:
            entry=skill.read('scholarhelm/SKILL.md').decode()
            for name,anchor in [('source-review','follow-profile-leads'),('evaluation','when-an-answer-misses')]:
                path='references/'+name+'.md'
                self.assertIn(path+'#'+anchor,entry)
                ref=skill.read('scholarhelm/'+path).decode()
                self.assertIn(anchor,ref.lower().replace(' ','-'))
            discovery=skill.read('scholarhelm/references/source-review.md').decode()
            recovery=skill.read('scholarhelm/references/evaluation.md').decode()
        guide=(root/'ScholarHelm.txt').read_text()
        for text in (discovery,guide):
            for term in ('bilateral','labs','residence','foundation','internship'):
                self.assertIn(term,text)
        for text in (recovery,guide):
            for term in ('again','what changed','constraints'):
                self.assertIn(term,text)

    def test_public_package_sanity(self):
        for name in build.BUNDLE:
            text=(root/name).read_text()
            self.assertNotRegex(text,r'libfile_|Automation_[0-9a-f]{12}|/home/[^/]+/|/workspace/|[\w.-]+@[\w.-]+\.[a-z]{2,}')

    def test_chat_first(self):
        for path in (root/'ScholarHelm.txt',build.SKILL/'SKILL.md'):
            guide=path.read_text(encoding='utf8')
            self.assertIn('Ask directly in chat, one question at a time',guide)
            self.assertIn('Never require a form',guide)
        readme=(root/'README.md').read_text(encoding='utf8')
        self.assertNotIn('docs/images/worksheet.png',readme)
        self.assertNotIn('Create my prompt',readme)

    def test_plain_chat_download(self):
        page=build.build().decode('utf8')
        url=re.search(r'download="ScholarHelm.txt" href="data:text/plain;charset=utf-8;base64,([^"]+)"',page)
        guide=(root/'ScholarHelm.txt').read_bytes()
        self.assertEqual(b64decode(url[1],validate=True),guide)
        self.assertLess(len(guide),3200)
        for part in ('official sources','unverified','permission','nomination','renewal'):
            self.assertIn(part,guide.decode('utf8'))
        self.assertNotIn('SKILL.md',guide.decode('utf8'))

    def test_agent_skill_zip(self):
        with ZipFile(BytesIO(build.package(standalone=True))) as skill:
            self.assertIsNone(skill.testzip())
            self.assertEqual(len(skill.namelist()),len(build.BUNDLE)-1)
            self.assertIn('scholarhelm/SKILL.md',skill.namelist())
            self.assertIn('scholarhelm/LICENSE',skill.namelist())
            self.assertIn('scholarhelm/THIRD_PARTY_NOTICES.md',skill.namelist())
            for name in build.BUNDLE:
                if name=='plugin.json':
                    continue
                entry='scholarhelm/'+name.removeprefix(build.BASE)
                self.assertEqual(skill.read(entry),(root/name).read_bytes())

    def test_preview_and_downloads_agree(self):
        page=build.build().decode()
        self.assertIn('Preview '+json.loads((root/'plugin.json').read_text())['version'],page)
        for name,data in [('skill',build.package(standalone=True)),('plugin',build.package())]:
            link=re.search('download="ScholarHelm-'+name+r'.zip" href="data:application/zip;base64,([^"]+)"',page)
            self.assertEqual(b64decode(link[1],validate=True),data)
        self.assertIn('Minh · Vietnam',page)
        self.assertNotIn('../skills/scholarhelm/assets/icon.svg',page)
        for label in ('official text','Without scripts','nomination','consent'):
            self.assertIn(label,(build.SKILL/'SKILL.md').read_text())
