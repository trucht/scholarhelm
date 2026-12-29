"""Inject one bug at a time into disposable synthetic copies. Never edit originals."""
from pathlib import Path
import subprocess
import sys
import shutil
from tempfile import TemporaryDirectory

BASE=Path(__file__).resolve().parents[1]
FAULTS=[
    ('guard.py','first = pairs[0][0]','first = pairs[-1][0]','test_core.Gate.test_draft_repair_and_idempotence'),
    ('guard.py',"if False in values:","if False:","test_core.Gate.test_registered_cases"),
    ('guard.py',"return positive if all(values) else 'unknown'","return positive","test_core.Gate.test_unverified_does_not_become_approval"),
    ('guard.py',"if not scoped:","if False:","test_core.Gate.test_wrong_program_is_unknown_even_if_other_program_excludes"),
    ('organize.py','if approved is not True:','if False:','test_files.Workspace.test_consent_required'),
    ('make_slides.py',"content=escape(val.strip() or ui['missing'])","content=(val.strip() or ui['missing'])",'test_core.Artifacts.test_untrusted_slide_fields'),
    ('make_slides.py',r'@@(\w+)@@',r'@@(\\w+)@@','test_core.Artifacts.test_pages_and_navigation_template'),
    ('lesson_log.py','source == "hypothesis" or result != "pass"','False','test_core.Learning.test_no_unverified_activation')
]


def probe():
    detected=0
    with TemporaryDirectory() as tmp:
        root=Path(tmp)
        for folder in ('tools','tests','eval','skills'):
            shutil.copytree(BASE/folder,root/folder,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        for filename,expected,fault,test in FAULTS:
            def run():
                return subprocess.run([sys.executable,'-B','-m','unittest',test],
                                      cwd=root/'tests',text=True,capture_output=True)
            target=root/'skills/scholarhelm/scripts'/filename
            original=target.read_text(encoding='utf8')
            if expected not in original or run().returncode!=0:
                raise SystemExit('Check baseline or update the mutation: '+test)
            try:
                target.write_text(original.replace(expected,fault,1),encoding='utf8')
                result=run()
                caught=result.returncode==1 and 'FAIL:' in result.stderr and 'ERROR:' not in result.stderr
                print('caught' if caught else 'review',test)
                detected+=int(caught)
            finally:
                target.write_text(original,encoding='utf8')
    print(f'{detected}/{len(FAULTS)} injected failures caught')
    if detected!=len(FAULTS):
        raise SystemExit(1)


if __name__=='__main__':
    probe()
