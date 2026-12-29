"""Turn a checked failure into a synthetic regression and a matched control."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUITE = ROOT/'eval/regressions'
# Independent expectations, reviewed with the gate contract. No free text inputs.
CHECKS = {
    'same_cycle':'scope_or_evidence', 'same_program':'scope_or_evidence',
    'official':'scope_or_evidence', 'listed':'eligibility_excluded',
    'eligible':'eligibility_excluded', 'tuition':'coverage_gap',
    'living':'coverage_gap', 'duration':'coverage_gap', 'other_costs':'coverage_gap',
    'all_stages':'incomplete_dates'
}


def fixture(field, value):
    if field not in CHECKS or value not in ('unknown','no'):
        raise ValueError('Only a supported check and a failure category are allowed')
    flag = CHECKS[field]
    if value == 'unknown':
        flag = {'eligibility_excluded':'eligibility_unknown',
                'coverage_gap':'coverage_unknown'}.get(flag,flag)
    state = 'blocked' if flag == 'eligibility_excluded' else 'review'
    return dict(field=field, failed=dict(value=False if value=='no' else None,
                state=state, flag=flag), control=dict(value=True,state='prepare',flag=None))


def register(field, value, directory=SUITE):
    obj = fixture(field,value)
    path = directory/(field+'-'+value+'.json')
    if path.exists():
        if json.loads(path.read_text(encoding='utf8')) != obj:
            raise ValueError('Existing case differs. Review rather than overwrite.')
        return False
    with path.open('x',encoding='utf8') as out:
        json.dump(obj,out,indent=2)
        out.write('\n')
    return True


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('field',choices=CHECKS)
    parser.add_argument('value',choices=['unknown','no'])
    args=parser.parse_args()
    print('Added failure and control.' if register(args.field,args.value) else 'Already covered.')
