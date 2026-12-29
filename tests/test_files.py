import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import subprocess,json

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'skills/scholarhelm/scripts'))
from organize import organize
from workspace import blank_zip


class Workspace(unittest.TestCase):
    def setUp(self):
        d=TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.base=Path(d.name).resolve()
        self.target=self.base/'kit'
        self.source=self.base/'file.pdf'
        self.source.write_bytes(b'synthetic')
        self.plan=[dict(type='degree',path=str(self.source))]

    def test_consent_required(self):
        with self.assertRaises(PermissionError):
            organize(self.plan,self.target)
        self.assertFalse(self.target.exists())
        self.assertEqual(self.source.read_bytes(),b'synthetic')

    def test_no_replacement(self):
        self.target.mkdir()
        with self.assertRaises(ValueError):
            organize(self.plan,self.target,approved=True)

    def test_duplicate_filename_preserves_both(self):
        other=self.base/'dir'/'file.pdf'
        other.parent.mkdir()
        other.write_bytes(b'other')
        records=organize(self.plan+[dict(type='degree',path=str(other))],self.target,approved=True)
        self.assertEqual([(self.target/i['file']).read_bytes() for i in records],[b'synthetic',b'other'])
        self.assertTrue(other.exists() and self.source.exists())

    def test_reject_unknown_type_and_link(self):
        alias=self.base/'alias.pdf'
        alias.symlink_to(self.source)
        for item in [dict(type='../../path',path=str(self.source)),dict(type='degree',path=str(alias))]:
            with self.assertRaises(ValueError):
                organize([item],self.target,approved=True)
        self.assertFalse(self.target.exists())

    def test_blank_kit(self):
        dest=self.base/'blank.zip'
        blank_zip(dest)
        with ZipFile(dest) as z:
            self.assertIsNone(z.testzip())
            self.assertIn('ScholarHelm/01-Scans/02-Degree/',z.namelist())
            self.assertNotIn('file.pdf',''.join(z.namelist()))
        with self.assertRaises(FileExistsError):
            blank_zip(dest)

    def test_cli(self):
        plan=self.base/'plan.json'
        plan.write_text(json.dumps(self.plan))
        cmd=[sys.executable,'-B',root/'skills/scholarhelm/scripts/organize.py',plan,self.target]
        self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0)
        self.assertFalse(self.target.exists())
        subprocess.run([*cmd,'--approved-copy'],check=True,capture_output=True)
        self.assertEqual((self.target/'01-Scans/02-Degree/file.pdf').read_bytes(),b'synthetic')
