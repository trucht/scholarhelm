"""Build the offline worksheet and optional release assets from approved files."""
import argparse
from hashlib import sha256
from base64 import b64encode
from html import escape
from io import BytesIO
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo, ZIP_STORED

ROOT=Path(__file__).resolve().parents[1]
BASE='skills/scholarhelm/'
SKILL=ROOT/BASE
OUTPUT=ROOT/'output/dev/index.html'
SKILL_FILES=[
  "SKILL.md",
  "references/updates.md",
  "references/academic-review.md",
  "references/notifications.md",
  "scripts/subscriptions.py",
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


def package(*, standalone=False):
    """Ship the same source files under each host's expected ZIP layout."""
    dest=BytesIO()
    with ZipFile(dest,'w') as z:
        for name in BUNDLE:
            if standalone and name=='plugin.json':
                continue
            path=ROOT/name
            if path.resolve()!=path or not path.is_file():
                raise ValueError('Check package input '+name)
            entry='scholarhelm/'+name.removeprefix(BASE) if standalone else name
            z.writestr(ZipInfo(entry),path.read_bytes(),compress_type=ZIP_STORED)
    return dest.getvalue()


ENGLISH=OUTPUT.with_name('english.html')

def build(lang='vi'):
    cases=json.loads((ROOT/'eval/cases.json').read_text(encoding='utf8'))
    feedback=json.loads((ROOT/'eval/feedback.json').read_text(encoding='utf8'))
    diagram=(SKILL/'assets/decision.html').read_text(encoding='utf8')
    import sys
    sys.path.insert(0,str(SKILL/'scripts'))
    import workspace
    blank=BytesIO()
    workspace.blank_zip(blank, lang=lang)
    from check_contrast import check_profile, styles
    check_profile((SKILL/'assets/profile.html').read_text(encoding='utf8'))
    styles(diagram)
    local_map=(ROOT/'web/decision.vi.svg').read_text(encoding='utf8')
    leaf=(SKILL/'assets/icon.svg').read_text(encoding='utf8')
    story=(ROOT/'examples/minh.md').read_text(encoding='utf8')
    story=story.replace('<img src="../skills/scholarhelm/assets/icon.svg" width="24" height="24" alt="">',leaf)
    chat=(ROOT/'ScholarHelm.txt').read_bytes()
    values={
        'VERSION':escape(json.loads((ROOT/'plugin.json').read_text())['version']),
        'STORY':story,
        'GUIDE':escape(chat.decode('utf8')),
        'TXT':b64encode(chat).decode(),
        'SKILL':b64encode(package(standalone=True)).decode(),
        'KIT':b64encode(blank.getvalue()).decode(),
        'LICENSE':re.search(r'<!-- Adapted.*?-->',diagram,re.S)[0],
        'LEAF':leaf,
        'MAP':re.search(r'<svg .*?</svg>',local_map,re.S)[0],
        'FEEDBACK':json.dumps(feedback,ensure_ascii=False).replace('<',r'\u003c'),
        'CASES':json.dumps(cases,ensure_ascii=False).replace('<',r'\u003c'),
        'ZIP':b64encode(package()).decode(),
        'DECK':b64encode((SKILL/'assets/profile.html').read_bytes()).decode(),
    }
    page=(ROOT/'web/template.html').read_text(encoding='utf8')
    js=(ROOT/'web/app.js').read_text(encoding='utf8')
    if lang=='en':
        head=page.split('<body>')[0].replace('lang="vi"', 'lang="en"').replace('Hành trình học bổng','Scholarship worksheet')
        page=head+'<body>\n'+(ROOT/'web/english.html').read_text(encoding='utf8')
        values['RENDER']=js[js.index('function escapeText'):js.index('function rate(')].replace(
            'HỒ SƠ HỌC BỔNG','SCHOLARSHIP PLAN').replace('Chưa có dữ liệu','To be confirmed').replace(
            "lang:'vi',title:'Hồ sơ học bổng',sections,prev:'Trước',next:'Sau',print:'In / PDF'",
            "lang:'en',title:'Scholarship plan',sections,prev:'Previous',next:'Next',print:'Print / PDF'")
    page=page.replace('%%SCRIPT%%',js)
    ready=re.sub(r'%%([A-Z]+)%%',lambda m:values[m[1]],page)
    styles(ready)
    return ready.encode('utf8')


def artifacts(directory, page):
    directory.mkdir(exist_ok=False, parents=True)
    files={'ScholarHelm-plugin.zip':package(), 'minh.html':(ROOT/'examples/minh.html').read_bytes(),
           'ScholarHelm-skill.zip':package(standalone=True),
           'ScholarHelm.txt':(ROOT/'ScholarHelm.txt').read_bytes()}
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
    from distribution import distribution
    distribution(BUNDLE, bool(args.check or args.artifacts))
    expected=build()
    # The historical worksheet is only a local regression fixture.
    OUTPUT.parent.mkdir(parents=True,exist_ok=True)
    OUTPUT.write_bytes(expected)
    ENGLISH.write_bytes(build('en'))
    for plugin in (False,True):
        dest=ROOT/'packages'/('ScholarHelm-plugin.zip' if plugin else 'ScholarHelm-skill.zip')
        data=package(standalone=not plugin)
        if args.check or args.artifacts:
            if not dest.exists() or dest.read_bytes()!=data:
                raise SystemExit('Rebuild '+dest.name)
        else:
            dest.parent.mkdir(exist_ok=True)
            dest.write_bytes(data)
    if args.artifacts:
        artifacts(args.artifacts,expected)
    if not args.check:
        print('Built direct downloads and local test fixtures')
