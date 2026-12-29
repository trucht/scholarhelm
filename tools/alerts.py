"""Gate verified opportunity alerts locally. Never write applicant data."""
import hashlib
import json
from urllib.parse import urlsplit


def evaluate(record, profile, delivered):
    if record.get('kind') != 'award':
        return 'reference', None
    if record.get('verified') is not True or urlsplit(record.get('source','')).scheme != 'https':
        return 'review', None
    for field in ('degree','destination','citizenship','field','intake'):
        if not record.get(field) or not profile.get(field):
            return 'review', None
        if record[field] not in ('*',profile[field]):
            return 'outside', None
    checks = ['eligible','open',*profile['required']]
    if any(record.get(k) is False for k in checks):
        return 'outside', None
    if any(record.get(k) is not True for k in checks):
        return 'review', None
    keys = ('issuer','award','school','programme','intake','route','deadline','terms')
    if not all(record.get(k) for k in keys):
        return 'review', None
    fingerprint = hashlib.sha256(json.dumps([record[k] for k in keys]).encode()).hexdigest()
    return ('duplicate' if fingerprint in delivered else 'notify'), fingerprint
