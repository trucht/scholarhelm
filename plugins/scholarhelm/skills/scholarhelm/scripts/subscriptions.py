"""Pure subscription planner for hosts. Inputs come from the authenticated scheduler."""
from datetime import timedelta
from zoneinfo import ZoneInfo

FILTERS = frozenset(('degree','field','destination','citizenship','residence','intake',
                     'funding','award','language','interests'))
TITLE = 'ScholarHelm alerts'


def plan(account, tasks, action, now, zone, *, private=False, supported=False,
         approved=None, requested=None):
    """Use a private account-scoped task list. Dispatch only the single returned action."""
    if not account or private is not True or tasks is None:
        return {'action':'blocked'}
    own = [t for t in tasks if t.get('owner') == account and
           (t.get('title') == TITLE or t.get('equivalent') is True)]
    if len(own)>1 or any(not t.get('id') for t in own):
        return {'action':'clarify'}
    task = own[0] if own else None
    if action == 'stop':
        return {'action':'pause','id':task['id']} if task else {'action':'absent'}
    if action not in ('subscribe','update','resume') or supported is not True:
        return {'action':'blocked'}
    if not requested or not requested.get('degree') or not (requested.keys() <= FILTERS):
        return {'action':'invalid'}
    if any(not isinstance(v,str) or not v.strip() or len(v)>120 or '\n' in v
           for v in requested.values()):
        return {'action':'invalid'}
    # approved is the snapshot bound to the specific yes in the host's private UI.
    if approved != {'owner':account,'action':action,'filters':requested,'timezone':zone}:
        return {'action':'consent'}
    if task and action == 'subscribe':
        if task.get('filters') != requested:
            return {'action':'clarify'}
        return {'action':'existing' if task.get('active') else 'paused','id':task['id']}
    if action != 'subscribe':
        if not task:
            return {'action':'absent'}
        if action == 'resume' and requested != task.get('filters'):
            return {'action':'clarify'}
        return {'action':action,'id':task['id'],'filters':dict(requested)}
    if now.tzinfo is None:
        raise ValueError('Use an aware host timestamp')
    local = now.astimezone(ZoneInfo(zone))
    start = local.replace(hour=8,minute=0,second=0,microsecond=0)
    if start <= local:
        start += timedelta(days=1)
    return dict(action='create',title=TITLE,filters=dict(requested),timing_mode='condition_watch',
                schedule=f'BEGIN:VEVENT\nDTSTART;TZID={zone}:{start:%Y%m%dT%H%M%S}\nRRULE:FREQ=DAILY\nEND:VEVENT')
