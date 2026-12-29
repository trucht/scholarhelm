"""Build the offline worksheet and optional release assets from approved files."""
import argparse
from hashlib import sha256
from base64 import b64encode
from io import BytesIO
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo, ZIP_STORED

ROOT=Path(__file__).resolve().parents[1]
BASE='skills/scholarhelm/'
SKILL=ROOT/BASE
OUTPUT=ROOT/'docs/index.html'
SKILL_FILES=[
  "SKILL.md",
  "references/academic-review.md",
  "references/advising.md",
  "references/application.md",
  "references/checks.md",
  "references/decision-review.md",
  "references/evaluation.md",
  "references/learning.md",
  "references/maps.md",
  "references/slides.md",
  "references/source-review.md",
  "scripts/compare_lists.py",
  "scripts/guard.py",
  "scripts/lesson_log.py",
  "scripts/make_slides.py",
  "assets/decision.html",
  "assets/icon.svg",
  "assets/profile.html",
  "references/preparation.md",
  "references/workspace.md",
  "references/scope.md",
  "scripts/workspace.py",
  "scripts/organize.py",
  "scripts/sh_locale.py",
  "scripts/check_contrast.py",
  "assets/locales/en.json",
  "assets/locales/vi.json",
  "references/sources.json"
]
BUNDLE=['plugin.json','LICENSE','THIRD_PARTY_NOTICES.md'] + [BASE+item for item in SKILL_FILES]


def package():
    dest=BytesIO()
    with ZipFile(dest,'w') as z:
        for name in BUNDLE:
            path=ROOT/name
            if path.resolve()!=path or not path.is_file():
                raise ValueError('Check package input '+name)
            z.writestr(ZipInfo(name),path.read_bytes(),compress_type=ZIP_STORED)
    return dest.getvalue()


def build():
    cases=json.loads((ROOT/'eval/cases.json').read_text(encoding='utf8'))
    diagram=(SKILL/'assets/decision.html').read_text(encoding='utf8')
    import sys
    sys.path.insert(0,str(SKILL/'scripts'))
    import workspace
    blank=BytesIO()
    workspace.blank_zip(blank, lang='vi')
    from check_contrast import check_profile, styles
    check_profile((SKILL/'assets/profile.html').read_text(encoding='utf8'))
    styles(diagram)
    local_map=(ROOT/'web/decision.vi.svg').read_text(encoding='utf8')
    values={
        'KIT':b64encode(blank.getvalue()).decode(),
        'LICENSE':re.search(r'<!-- Adapted.*?-->',diagram,re.S)[0],
        'LEAF':(SKILL/'assets/icon.svg').read_text(encoding='utf8'),
        'MAP':re.search(r'<svg .*?</svg>',local_map,re.S)[0],
        'CASES':json.dumps(cases,ensure_ascii=False).replace('<',r'\u003c'),
        'ZIP':b64encode(package()).decode(),
        'DECK':b64encode((SKILL/'assets/profile.html').read_bytes()).decode(),
    }
    page=(ROOT/'web/template.html').read_text(encoding='utf8')
    js=(ROOT/'web/app.js').read_text(encoding='utf8')
    page=page.replace('%%SCRIPT%%',js)
    ready=re.sub(r'%%([A-Z]+)%%',lambda m:values[m[1]],page)
    styles(ready)
    return ready.encode('utf8')


def artifacts(directory, page):
    directory.mkdir(exist_ok=False, parents=True)
    files={'ScholarHelm-plugin.zip':package(), 'ScholarHelm.html':page}
    hashes=[]
    for filename, content in files.items():
        (directory/filename).write_bytes(content)
        hashes.append(sha256(content).hexdigest()+'  '+filename)
    (directory/'SHA256SUMS.txt').write_bytes(('\n'.join(hashes)+'\n').encode())


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    mode=p.add_mutually_exclusive_group()
    mode.add_argument('--check',action='store_true')
    mode.add_argument('--artifacts',type=Path,help='write plugin, HTML and checksums to a new directory')
    args=p.parse_args()
    expected=build()
    if args.check or args.artifacts:
        if not OUTPUT.is_file() or OUTPUT.read_bytes()!=expected:
            raise SystemExit('Offline file is out of date. Run python3 tools/build.py')
        print('Offline page and package match their sources.')
        if args.artifacts:
            artifacts(args.artifacts, expected)
    else:
        OUTPUT.parent.mkdir(exist_ok=True)
        OUTPUT.write_bytes(expected)
        print('Built docs/index.html')
