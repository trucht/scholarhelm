"""Prepare a new private scholarship workspace or blank ZIP. No file discovery."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import argparse
from sh_locale import load_locale

FOLDERS = [
    '01-Scans/01-Transcript/Alternate','01-Scans/02-Degree','01-Scans/03-Language',
    '01-Scans/04-Other','02-Documents/Translations','02-Documents/Certified',
    '02-Documents/Employment','02-Documents/References','02-Documents/Other',
    '03-CV/Originals','03-CV/Drafts','03-CV/Review','04-Evidence',
    '05-Applications/Template/01-Call','05-Applications/Template/02-Plan',
    '05-Applications/Template/03-CV','05-Applications/Template/04-Essays',
    '05-Applications/Template/05-Interview','05-Applications/Template/06-Final',
    '05-Applications/Template/07-Receipts','05-Applications/Template/08-Outcome',
    '06-Slides'
]


def templates(lang):
    """Use the English catalogue for paths. Translations supply text only."""
    base = load_locale("en")["workspace"]
    for key in base:
        if Path(key).is_absolute() or '..' in Path(key).parts or Path(key).suffix != '.txt':
            raise ValueError("Invalid template path")
    if lang == "en":
        return base
    translated = load_locale(lang)["workspace"]
    if set(translated) != set(base):
        raise ValueError("Template keys must match the English catalogue")
    return {key: translated[key] for key in base}


def create(path, lang="en"):
    files = templates(lang)
    path.mkdir(mode=0o700,parents=True,exist_ok=False)
    for name in FOLDERS:
        (path/name).mkdir(parents=True,exist_ok=True)
    for name,content in files.items():
        with (path/name).open('x',encoding='utf8') as out:
            out.write(content)


def blank_zip(stream, lang="en"):
    files = templates(lang)
    with ZipFile(stream,'x') as archive:
        for name in FOLDERS:
            archive.writestr(ZipInfo('ScholarHelm/'+name+'/'),b'')
        for name,content in files.items():
            archive.writestr(ZipInfo('ScholarHelm/'+name),content.encode(),compress_type=ZIP_DEFLATED)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('path',type=Path)
    cli.add_argument('--zip',action='store_true',help='create a blank ZIP instead of a folder')
    cli.add_argument("--lang", choices=("en","vi"), default="en", help="language of the blank templates")
    args=cli.parse_args()
    if args.zip:
        blank_zip(args.path, args.lang)
    else:
        create(args.path, args.lang)
