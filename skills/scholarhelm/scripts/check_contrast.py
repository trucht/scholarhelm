"""Check the built-in profile palette without a browser or network access.

The check covers the simple solid colours of assets/profile.html. Custom
layouts need a rendered test too. Never log the applicant's text.
"""
import argparse
from pathlib import Path
import re

MINIMUM = 4.5


def luminance(value):
    if not re.fullmatch(r'#[0-9a-fA-F]{6}', value):
        raise ValueError('Use an opaque six-digit hex colour in the profile template')
    rgb = [int(value[i:i+2], 16)/255 for i in (1, 3, 5)]
    linear = [c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in rgb]
    return sum(c*w for c, w in zip(linear, (.2126, .7152, .0722)))


def ratio(ink, paper):
    a, b = sorted((luminance(ink), luminance(paper)))
    return (b + .05)/(a + .05)


def styles(document):
    css = '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>', document, re.S | re.I))
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    if not css:
        raise ValueError('No embedded styles to inspect')
    if re.search(r'\.(?:dark|light)(?![\w-])', css, re.I):
        raise ValueError('Scope inverse colours to a named card, never a generic host theme class')
    return css


def check_profile(document):
    css = styles(document)
    rules = {}
    for group, block in re.findall(r'([^{}]+)\{([^{}]*)\}', css):
        props = {}
        for declaration in block.split(';'):
            key, sep, value = declaration.partition(':')
            if sep:
                props[key.strip()] = value.strip()
        for selector in group.split(','):
            rules.setdefault(selector.strip(), {}).update(props)

    def prop(selector, name):
        try:
            return rules[selector][name]
        except KeyError:
            raise ValueError(f'Check the profile rule for {selector} {name}') from None

    for selector, props in rules.items():
        if 'opacity' in props and props['opacity'] != '1':
            raise ValueError('Use opaque text instead of lowering contrast through opacity')
        if ('color' in props or 'background-color' in props) and selector not in (
                'body', 'footer', 'a', 'a:visited', 'a:hover', 'a:focus-visible',
                'button', 'button:last-child', 'button:disabled'):
            raise ValueError(f'Add an explicit contrast test for {selector}')
    pairs = [('body', 'body'), ('body', 'section'), ('footer', 'section')]
    pairs += [(key, 'section') for key in ('a', 'a:visited', 'a:hover', 'a:focus-visible')]
    pairs += [(key, key) for key in ('button', 'button:last-child', 'button:disabled')]
    values = []
    for fg, bg in pairs:
        score = ratio(prop(fg, 'color'), prop(bg, 'background'))
        if score < MINIMUM:
            raise ValueError(f'Insufficient contrast for {fg} on {bg} ({score:.2f} to 1)')
        values.append(score)
    return min(values)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('html', type=Path)
    parser.add_argument('--custom', action='store_true', help='check custom layouts for host theme collisions only')
    args = parser.parse_args()
    doc = args.html.read_text(encoding='utf8')
    if args.custom:
        styles(doc)
        print('No generic theme selectors. Check rendered colour pairs separately.')
    else:
        print(f'Minimum profile palette contrast {check_profile(doc):.2f} to 1')
