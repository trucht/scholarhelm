"""Watch public scholarship notices. No applicant data, credentials or automatic outreach."""
import hashlib
import json
import os
import re
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urldefrag
from urllib.request import Request, build_opener, HTTPRedirectHandler

ROOT = Path(__file__).resolve().parents[1]
KEY = re.compile(r'scholar|funding|fellowship|bursar|financial aid|奨学|application guid|\.pdf$', re.I)
LIMIT = 6_000_000


def allowed(url):
    u = urlsplit(url)
    return (u.scheme == 'https' and u.hostname in HOSTS and u.port in (None,443)
            and not u.username and not u.password)


def sources():
    rows = json.loads((ROOT/'skills/scholarhelm/references/sources.json').read_text())
    targets = {row['id']:row['url'] for row in rows}
    targets.update(json.loads((ROOT/'radar/sources.json').read_text()))
    return targets


HOSTS = {urlsplit(url).hostname for url in sources().values()}


class Redirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not allowed(newurl):
            raise ValueError('redirect outside approved hosts')
        return super().redirect_request(req,fp,code,msg,headers,newurl)


class Notice(HTMLParser):
    def __init__(self, url):
        super().__init__()
        self.url, self.skip, self.words, self.links = url, 0, [], set()
        self.anchor = None

    def handle_starttag(self, tag, attrs):
        if tag in ('script','style','noscript','svg','footer'):
            self.skip += 1
        if not self.skip and tag == 'a':
            self.anchor = (dict(attrs).get('href') or '', [])

    def handle_data(self, data):
        if not self.skip:
            self.words.append(data)
            if self.anchor:
                self.anchor[1].append(data)

    def handle_endtag(self, tag):
        if tag in ('script','style','noscript','svg','footer'):
            self.skip = max(0,self.skip-1)
        if tag == 'a' and self.anchor:
            href, label = self.anchor
            self.anchor = None
            url = urldefrag(urljoin(self.url,href))[0]
            if (href and url != self.url and allowed(url) and not urlsplit(url).query
                    and len(url)<500 and KEY.search(' '.join(label)+' '+urlsplit(url).path)):
                self.links.add(url)


def snapshot(url, data, mime, encoding='utf-8'):
    links = []
    if mime == 'application/pdf' and data.startswith(b'%PDF-'):
        content = data
    elif mime == 'text/html' and not urlsplit(url).path.lower().endswith('.pdf'):
        page = Notice(url)
        page.feed(data.decode(encoding,errors='replace'))
        visible = ' '.join(' '.join(page.words).split())
        if len(visible)<160 or re.search('verify you are human|just a moment[.]|access denied|captcha challenge', visible[:350],re.I):
            raise ValueError('unreadable page')
        content = visible.encode()
        links = sorted(page.links)
    else:
        raise ValueError('unexpected format')
    return dict(digest=hashlib.sha256(content).hexdigest(),links=links)


def fetch(url):
    if not allowed(url):
        raise ValueError('unapproved source')
    request = Request(url,headers={'User-Agent':'ScholarHelm/1.0 (+https://github.com/trucht/scholarhelm)'})
    with build_opener(Redirect()).open(request,timeout=15) as r:
        data = r.read(LIMIT+1)
        if len(data)>LIMIT or r.status!=200:
            raise ValueError('incomplete response')
        return snapshot(r.url,data,r.headers.get_content_type(),r.headers.get_content_charset() or 'utf-8')


def check(targets, previous, now, reader=fetch):
    state, report = {}, []
    for key,url in targets.items():
        old = previous.get(key)
        if old and old['url']!=url:
            old = None
        row = dict(id=key,url=url,checked=now)
        try:
            item = reader(url)
        except (OSError,ValueError,LookupError,EOFError) as e:
            if old:
                state[key] = old
            row.update(status='unavailable',last_success=old and old['checked'],
                       reason=str(getattr(e,'code',type(e).__name__)))
        else:
            fresh = set(item['links']) - set(old['links'] if old else [])
            changed = old and (item['digest']!=old['digest'] or item['links']!=old['links'])
            row.update(status='baseline' if not old else 'changed' if changed else 'unchanged',
                       added_links=sorted(fresh) if old else [],previous_check=old and old['checked'])
            state[key] = dict(url=url,checked=now,**item)
        report.append(row)
        print(key,row['status'],row.get('reason',''),flush=True)
    return state,report


def main():
    out = ROOT/'output/radar'
    out.mkdir(parents=True, exist_ok=True)
    path = out/'state.json'
    previous = json.loads(path.read_text()) if path.exists() else {}
    now = datetime.now(timezone.utc).isoformat(timespec='seconds')
    targets = sources()
    state,report = check(targets,previous,now)
    candidates = sorted({link for item in state.values() for link in item['links']} - set(targets.values()))
    for name,data in [('state',state),('report',report),('candidates',candidates)]:
        (out/(name+'.json')).write_text(json.dumps(data,indent=2)+'\n')
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as f:
            print('## ScholarHelm Radar · '+now+'\n',file=f)
            print('Changes require review. A baseline is the first successful check.\n',file=f)
            for r in report:
                print('- ['+r['id']+']('+r['url']+') — '+r['status']+' · '+str(len(r.get('added_links',[])))+' new links',file=f)
            print('\n'+str(len(candidates))+' candidate links in the review queue. See the radar artifact.',file=f)
    if not any(r['status']!='unavailable' for r in report):
        raise SystemExit('No sources available')


if __name__=='__main__':
    main()
