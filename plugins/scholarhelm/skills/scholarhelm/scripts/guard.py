"""Check a proposed recommendation against scoped, already researched facts."""
from datetime import date
import argparse
import json
from pathlib import Path

FIELDS = ('same_cycle','same_program','official','listed','eligible','tuition',
          'living','duration','other_costs','all_stages')
STAGES = ('nomination','admission','documents','scholarship','acceptance')


def day(value):
    if not isinstance(value, str) or date.fromisoformat(value).isoformat() != value:
        raise ValueError('Use a verified YYYY-MM-DD calendar date')
    return value


def decide(facts):
    """Derive a conservative summary. No contact, network or changes to evidence."""
    if type(facts) is not dict or set(facts) != set(FIELDS) | {'as_of','pending'}:
        raise ValueError('Supply only the required facts. Use null for unknowns.')
    if any(type(facts[k]) not in (bool, type(None)) for k in FIELDS):
        raise ValueError('Use true, false or null')
    pending = facts['pending']
    today = day(facts['as_of'])
    if type(pending) is not dict or set(pending) - set(STAGES):
        raise ValueError('Unrecognised deadline stage')
    pairs = sorted((day(v), k) for k,v in pending.items() if v is not None)
    scoped = all(facts[k] is True for k in ('same_cycle','same_program','official'))
    qualification = [facts[k] for k in ('listed','eligible')]
    costs = [facts[k] for k in ('tuition','living','duration','other_costs')]

    def classify(values, positive, negative):
        if not scoped:
            return 'unknown'
        if False in values:
            return negative
        return positive if all(values) else 'unknown'

    eligibility = classify(qualification, 'supported', 'excluded')
    coverage = classify(costs, 'covered', 'gap')
    complete = (scoped and facts['all_stages'] is True and
                bool(pairs) and len(pairs) == len(pending))
    first = pairs[0][0] if complete else None
    stages = [k for d,k in pairs if d == first]
    flags = []
    if not scoped:
        flags.append('scope_or_evidence')
    if eligibility != 'supported':
        flags.append('eligibility_' + eligibility)
    if coverage != 'covered':
        flags.append('coverage_' + coverage)
    if not complete:
        flags.append('incomplete_dates')
    elif first <= today:
        flags.append('check_cutoff_now')
    state = 'blocked' if eligibility == 'excluded' else ('review' if flags else 'prepare')
    return dict(eligibility=eligibility, coverage=coverage, first_day=first,
                first_stages=stages, state=state, flags=flags)


def audit(record):
    if type(record) is not dict or set(record) != {'facts','draft'}:
        raise ValueError('Expected facts and draft')
    draft = record['draft']
    expected = decide(record['facts'])
    if type(draft) is not dict or set(draft) - set(expected):
        raise ValueError('Unexpected draft fields')
    changes = [key for key in expected if key not in draft or draft[key] != expected[key]]
    return dict(changed=changes, summary=expected)


def repair(record):
    """Change derived fields only. Recheck from scratch before returning."""
    result = audit(record)
    fixed = dict(facts=record['facts'], draft=result['summary'])
    if audit(fixed)['changed']:
        raise RuntimeError('Repair failed verification')
    return fixed


DISPLAY_FIELDS = ('name', 'amount', 'coverage', 'self_pay', 'deadline')


def recommendations(rows):
    """Keep each award separate. Missing evidence stays visible, never zero."""
    if not isinstance(rows, list) or not rows:
        raise ValueError('Supply at least one award')
    result = []
    for row in rows:
        if not isinstance(row, dict) or set(row) - set(DISPLAY_FIELDS):
            raise ValueError('Unexpected recommendation fields')
        item = {}
        for key in DISPLAY_FIELDS:
            value = row.get(key)
            if value is not None and not isinstance(value, str):
                raise ValueError('Use descriptive text with units or null')
            item[key] = (value or '').strip() or 'Unverified'
        if item['name'] == 'Unverified':
            raise ValueError('Keep unnamed leads outside recommendations')
        result.append(item)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    parser.add_argument('--repair',type=Path, help='write a separate new local JSON file')
    parser.add_argument('--recommendations', action='store_true',
                        help='normalise per-award display fields only')
    args = parser.parse_args()
    try:
        record = json.loads(args.input.read_text(encoding='utf-8-sig'))
        if args.recommendations:
            if args.repair:
                raise ValueError('Cannot repair evidence in display mode')
            print(json.dumps(recommendations(record), ensure_ascii=False, indent=2))
            return 0
        result = audit(record)
        if args.repair:
            candidate = repair(record)
            with args.repair.open('x', encoding='utf-8') as dest:
                json.dump(candidate,dest,indent=2)
        print(json.dumps(result,indent=2))
        if result['summary']['state'] != 'prepare':
            return 2
        return int(bool(result['changed']) and not args.repair)
    except (OSError,ValueError,TypeError):
        print('Cannot verify record or create a fresh output. Review manually.')
        return 3


if __name__ == '__main__':
    raise SystemExit(main())
