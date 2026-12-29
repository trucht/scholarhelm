"""Copy only explicitly approved paths to a NEW local workspace."""
import argparse
from filecmp import cmp
import json
from pathlib import Path
import shutil
from workspace import create

TYPES={
    'transcript':'01-Scans/01-Transcript','alternate':'01-Scans/01-Transcript/Alternate',
    'degree':'01-Scans/02-Degree','language':'01-Scans/03-Language',
    'translation':'02-Documents/Translations','certified':'02-Documents/Certified',
    'employment':'02-Documents/Employment','reference':'02-Documents/References',
    'cv':'03-CV/Originals','other':'02-Documents/Other'
}
EXTENSIONS={'.pdf','.jpg','.jpeg','.png','.docx','.webp','.heic','.tif','.tiff','.odt','.txt'}


def organize(items,target,*,approved=False,lang="en"):
    if approved is not True:
        raise PermissionError('Confirm exact sources, copy and destination before proceeding.')
    if type(items) is not list or not items or target.exists() or target.is_symlink():
        raise ValueError('Use an approved list and unused folder')
    plan=[]
    used=set()
    for item in items:
        if (type(item) is not dict or set(item)!={'path','type'} or
            type(item['path']) is not str or type(item['type']) is not str or
            item['type'] not in TYPES):
            raise ValueError('Check an approved category and path')
        src=Path(item['path'])
        if (not src.is_absolute() or src.resolve()!=src or not src.is_file() or
            src.suffix.lower() not in EXTENSIONS or src.name.startswith('.') or
            '\\' in src.name or any(ord(c)<32 for c in src.name)):
            raise ValueError('Only regular approved documents at exact absolute paths')
        rel=Path(TYPES[item['type']])/src.name
        n=1
        while str(rel).casefold() in used:
            n+=1
            rel=rel.with_name(src.stem+'-'+str(n)+src.suffix)
        used.add(str(rel).casefold())
        plan.append((src,rel))
    create(target, lang)
    manifest=[]
    for src,rel in plan:
        dest=target/rel
        with src.open('rb') as data, dest.open('xb') as out:
            shutil.copyfileobj(data,out)
        if not cmp(src,dest,shallow=False):
            raise OSError('Copy verification failed. Stop and inspect partial workspace.')
        manifest.append({'file':rel.as_posix(),'bytes':dest.stat().st_size})
    with (target/'Inventory.json').open('x',encoding='utf8') as out:
        json.dump(manifest,out,ensure_ascii=False,indent=2)
    return manifest


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan',type=Path)
    parser.add_argument('new_folder',type=Path)
    parser.add_argument('--approved-copy',action='store_true')
    parser.add_argument("--lang", choices=("en","vi"), default="en")
    args=parser.parse_args()
    if not args.approved_copy:
        parser.error('Obtain user consent before reading a plan or touching files.')
    data=json.loads(args.plan.read_text(encoding='utf-8-sig'))
    print('Verified copies:',len(organize(data,args.new_folder,approved=True,lang=args.lang)))
