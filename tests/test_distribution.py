import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import distribution
import build


class Distribution(unittest.TestCase):
    def test_marketplaces(self):
        for file in ('.agents/plugins/marketplace.json','.claude-plugin/marketplace.json'):
            catalog = json.loads((ROOT/file).read_text())
            self.assertEqual(catalog['name'],'scholarhelm-tools')
            plugin, = catalog['plugins']
            self.assertEqual(plugin['name'],'scholarhelm')
            source = plugin['source']
            if isinstance(source,dict):
                self.assertEqual(source['source'],'local')
                source=source['path']
            self.assertEqual(source,'./plugins/scholarhelm')
            self.assertEqual((ROOT/source).resolve(),distribution.DEST)

    def test_exact_bundle_and_versions(self):
        distribution.distribution(build.BUNDLE,True)
        self.assertEqual(set(p.relative_to(distribution.DEST).as_posix()
            for p in distribution.DEST.rglob('*') if p.is_file()),
            set(build.BUNDLE)|{'.claude-plugin/plugin.json'})

    def test_private_state_outside_package(self):
        self.assertFalse(any(name.startswith(('.', 'output/', 'profiles/')) or
            name.endswith('Lessons.md') for name in build.BUNDLE))
        self.assertIn('Never edit applicant files',(distribution.DEST/'skills/scholarhelm/references/updates.md').read_text())
