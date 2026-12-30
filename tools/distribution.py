"""Create and verify deterministic marketplace files using the package allowlist."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'plugins/scholarhelm'


def distribution(bundle, check):
    manifest = json.loads((ROOT/'plugin.json').read_text())
    version = manifest['version']
    if not re.fullmatch(r'(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}', version):
        raise ValueError('Use a stable semantic version')
    if not (ROOT/'CHANGELOG.md').read_text().startswith('# ScholarHelm releases\n\n## '+version+'\n'):
        raise ValueError('Add the current release notes first')
    for file in ('ScholarHelm.txt', 'skills/scholarhelm/SKILL.md'):
        if 'ScholarHelm '+version not in (ROOT/file).read_text():
            raise ValueError('Update version in '+file)
    portable = {key:manifest[key] for key in ('name','description','version')}
    expected = {DEST/name:(ROOT/name).read_bytes() for name in bundle}
    for path, data in [(DEST/'.claude-plugin/plugin.json',portable),
                       (ROOT/'version.json',dict(version=version,
                        releases='https://github.com/trucht/scholarhelm/releases/latest'))]:
        expected[path]=(json.dumps(data,indent=2)+'\n').encode()
    for file in DEST.rglob('*'):
        if file.is_symlink() or (file.is_file() and file not in expected):
            raise ValueError('Review unexpected marketplace file '+str(file))
    for path, data in expected.items():
        if path.resolve()!=path:
            raise ValueError('Unexpected symlink')
        if check:
            if not path.is_file() or path.read_bytes()!=data:
                raise ValueError('Regenerate '+str(path))
        else:
            path.parent.mkdir(exist_ok=True,parents=True)
            path.write_bytes(data)
