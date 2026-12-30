"""Read localised text from bundled resources without using input as a path."""
import json
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def load_locale(lang):
    if lang not in ('en', 'vi'):
        raise ValueError('Use an available language catalogue')
    return json.loads((ASSETS / 'locales' / (lang + '.json')).read_text(encoding='utf8'))
