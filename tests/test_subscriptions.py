from datetime import datetime, timezone
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'skills/scholarhelm/scripts'))
from subscriptions import plan, TITLE


class Subscriptions(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026,12,29,6,tzinfo=timezone.utc)
        self.filters = dict(degree='MS',funding='full',destination='Asia')
        self.zone = 'Asia/Ho_Chi_Minh'
        self.a = dict(owner='A',id='A1',title=TITLE,active=True,filters=self.filters)
        self.b = dict(owner='B',id='B1',title=TITLE,active=True,filters={'degree':'BA'})

    def call(self, tasks, action='subscribe', **kw):
        consent=dict(owner='A',filters=self.filters,action=action,timezone=self.zone)
        opts=dict(private=True,supported=True,approved=consent,requested=self.filters)
        return plan('A',tasks,action,self.now,self.zone,**(opts|kw))

    def test_packaged_instructions(self):
        root=Path(__file__).resolve().parents[1]
        guide=(root/'ScholarHelm.txt').read_text()
        instructions=(root/'skills/scholarhelm/references/notifications.md').read_text()
        for text in (guide,instructions):
            for phrase in ('first','private','consent','baseline','quiet','stop','condition'):
                self.assertIn(phrase,text.lower())

    def test_accounts_are_isolated(self):
        new=self.call([self.b])
        self.assertEqual(new['action'],'create')
        self.assertEqual(new['schedule'].splitlines()[1],'DTSTART;TZID=Asia/Ho_Chi_Minh:20261230T080000')
        self.assertNotIn('B1',str(new))
        self.assertEqual(self.call([self.b],'stop')['action'],'absent')
        self.assertEqual(self.call([self.a,self.b],'stop'),dict(action='pause',id='A1'))

    def test_consent_is_scoped(self):
        for value in (None,False,True,dict(owner='B',action='subscribe',filters=self.filters,timezone=self.zone)):
            self.assertEqual(self.call([],approved=value)['action'],'consent')
        self.assertEqual(self.call([],requested=dict(degree='PhD'))['action'],'consent')
        self.assertEqual(self.call([],requested=dict(degree='MS',email='private'))['action'],'invalid')

    def test_no_duplicate(self):
        self.assertEqual(self.call([self.a])['action'],'existing')
        self.assertEqual(self.call([dict(self.a,active=False)])['action'],'paused')
        self.assertEqual(self.call([self.a,self.a])['action'],'clarify')
        self.assertEqual(self.call([self.a],'update')['id'],'A1')

    def test_fail_closed(self):
        for value in (self.call(None),self.call([],private=False),self.call([],supported=False)):
            self.assertEqual(value['action'],'blocked')

    def test_dst_and_first_morning(self):
        z='America/New_York'
        opts=dict(private=True,supported=True,approved=dict(owner='A',action='subscribe',
                  filters=self.filters,timezone=z),requested=self.filters)
        for hour,day in [(11,'07'),(15,'08')]:
            result=plan('A',[],'subscribe',datetime(2026,3,7,hour,tzinfo=timezone.utc),z,**opts)
            self.assertIn('202603'+day+'T080000',result['schedule'])
