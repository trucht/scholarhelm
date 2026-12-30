"""Render a private self-contained HTML profile from a small JSON object."""
import json
import re
from html import escape
from pathlib import Path
from argparse import ArgumentParser

from guard import recommendations, DISPLAY_FIELDS
from sh_locale import ASSETS, load_locale
from check_contrast import check_profile

FIELDS = ('goal', 'strength', 'options', 'cost', 'gaps', 'action')
CONTROLS = ('title', 'prev', 'next', 'print', 'missing')


def fill(template, values):
    return re.sub(r'@@(\w+)@@', lambda m: values[m[1]], template)


def render(data):
    if not isinstance(data, dict) or set(data) - set(FIELDS) - {'lang', 'labels', 'ui', 'awards', 'award_labels', 'unknown'}:
        raise ValueError('Unexpected report field')
    lang = data.get('lang', 'en')
    if not isinstance(lang, str) or not re.fullmatch('[a-z]{2,3}(-[A-Za-z0-9]{2,8})*', lang):
        raise ValueError('Invalid language')
    base = lang.split('-')[0]
    ui = load_locale(base if base in ('vi', 'en') else 'en')['slides']
    overrides = data.get('ui', {})
    if not isinstance(overrides, dict) or set(overrides) - set(CONTROLS):
        raise ValueError('Unexpected interface labels')
    ui.update(overrides)
    labels = data.get('labels', ui['labels'])
    if not isinstance(labels, list) or len(labels) != 6:
        raise ValueError('Provide six headings')
    if not all(isinstance(x, str) and x.strip() for x in labels + [ui[key] for key in CONTROLS]):
        raise ValueError('Use nonempty text for headings and interface labels')
    if 'awards' in data:
        headers = data.get('award_labels', ['Scholarship', 'Funding', 'Covers', 'You pay', 'Deadline'])
        unknown = data.get('unknown', 'Unverified')
        if (not isinstance(headers, list) or len(headers) != len(DISPLAY_FIELDS)
                or not all(isinstance(v, str) and v.strip() for v in headers + [unknown])):
            raise ValueError('Provide five field labels and an unknown marker')
        blocks = []
        for row in recommendations(data['awards']):
            blocks.append('\n'.join(label + ': ' + (unknown if row[key] == 'Unverified' else row[key])
                                    for label, key in zip(headers, DISPLAY_FIELDS)))
        data = dict(data, options='\n\n'.join(blocks + ([data['options']] if data.get('options') else [])))
    template = (ASSETS / 'profile.html').read_text(encoding='utf8')
    card = re.search(r'<!-- CARD (.*?) END -->', template)[1]
    template = re.sub(r'<!-- CARD .*? END -->', '', template)
    output = []
    for n, key in enumerate(FIELDS, 1):
        val = data.get(key, '')
        if not isinstance(val, str):
            raise ValueError('Expected plain text for ' + key)
        output.append(fill(card, dict(num=str(n), width=str(round(n*100/6)),
                                     label=escape(labels[n-1]), content=escape(val.strip() or ui['missing']),
                                     tag=escape(ui['title'].upper()))))
    values = {key: escape(ui[key]) for key in CONTROLS}
    result = fill(template, dict(values, lang=lang, sections='\n'.join(output)))
    check_profile(result)
    return result


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    result = render(json.loads(args.input.read_text(encoding='utf-8-sig')))
    with args.output.open('x', encoding='utf8') as f:
        f.write(result)
