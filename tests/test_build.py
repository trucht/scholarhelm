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
        self.assertEqual(len(files),2)
        self.assertEqual(b64decode(files[0]),build.package())
        with ZipFile(BytesIO(b64decode(files[0]))) as plugin:
            self.assertEqual(set(plugin.namelist()),set(build.BUNDLE))
            self.assertEqual(json.loads(plugin.read('plugin.json'))['name'],'scholarhelm')
            for name in plugin.namelist():
                self.assertEqual(plugin.read(name),(root/name).read_bytes())
        with ZipFile(BytesIO(b64decode(files[1]))) as kit:
            self.assertIsNone(kit.testzip())
            self.assertTrue(all(n.startswith('ScholarHelm/') and '..' not in n for n in kit.namelist()))

    def test_consent_and_scope_routes(self):
        text=(build.SKILL/'SKILL.md').read_text()
        self.assertIn('Obtain explicit scoped consent',text)
        self.assertIn('references/scope.md',text)
        self.assertIn('references/preparation.md',text)

    def test_public_package_sanity(self):
        for name in build.BUNDLE:
            text=(root/name).read_text()
            self.assertNotRegex(text,r'libfile_|Automation_[0-9a-f]{12}|/home/[^/]+/|/workspace/|[\w.-]+@[\w.-]+\.[a-z]{2,}')
