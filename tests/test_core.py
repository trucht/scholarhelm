"""Run offline with python3 -B -m unittest discover -s tests -v."""
import copy
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/'skills/scholarhelm'
sys.path[:0]=[str(SKILL/'scripts'),str(ROOT/'tools')]
import compare_lists as lists
import guard
import lesson_log as log
import make_slides
import regression


def clean(**changes):
    facts = dict.fromkeys(guard.FIELDS,True)
    facts.update(as_of='2028-01-03',
                 pending=dict(scholarship='2028-02-15',nomination='2028-01-25'))
    facts.update(changes)
    return facts


class Gate(unittest.TestCase):
    def test_draft_repair_and_idempotence(self):
        record=dict(facts=clean(),draft={'first_day':'2028-02-15'})
        original=copy.deepcopy(record)
        fixed=guard.repair(record)
        self.assertEqual(record,original)
        self.assertEqual(fixed['draft']['first_day'],'2028-01-25')
        self.assertEqual(guard.repair(fixed),fixed)
        self.assertEqual(guard.audit(fixed)['changed'],[])

    def test_unverified_does_not_become_approval(self):
        for field in guard.FIELDS:
            for val in [False,None]:
                with self.subTest(field=field,val=val):
                    result=guard.repair(dict(facts=clean(**{field:val}),draft={'state':'prepare'}))
                    self.assertNotEqual(result['draft']['state'],'prepare')

    def test_ties(self):
        out=guard.decide(clean(pending={'documents':'2028-01-25','nomination':'2028-01-25'}))
        self.assertEqual(out['first_stages'],['documents','nomination'])

    def test_earlier_unresolved_cutoff(self):
        for dates in [{},{'nomination':None,'scholarship':'2028-02-15'}]:
            out=guard.decide(clean(pending=dates))
            self.assertIsNone(out['first_day'])
            self.assertEqual(out['state'],'review')

    def test_late_or_today(self):
        for stamp in ['2028-01-02','2028-01-03']:
            out=guard.decide(clean(pending={'documents':stamp}))
            self.assertIn('check_cutoff_now',out['flags'])

    def test_invalid_records(self):
        for facts in [clean(listed=1),clean(email='x'),clean(official='true'),
                      clean(pending={'na':'2028-01-23'}),clean(as_of='2027-02-29'),{}]:
            with self.assertRaises(ValueError):
                guard.decide(facts)

    def test_wrong_program_is_unknown_even_if_other_program_excludes(self):
        result=guard.decide(clean(same_program=False,listed=False))
        self.assertEqual(result['eligibility'],'unknown')
        self.assertEqual(result['coverage'],'unknown')

    def test_cli_does_not_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            src=Path(d)/'input.json'
            dest=Path(d)/'output.json'
            def call(*args):
                return subprocess.run([sys.executable,'-B',SKILL/'scripts/guard.py',src,*args],
                                      capture_output=True).returncode
            src.write_text(json.dumps(dict(facts=clean(),draft={})))
            self.assertEqual(call(),1)
            self.assertEqual(call('--repair',dest),0)
            self.assertEqual(call('--repair',dest),3)
            src.write_text(json.dumps(dict(facts=clean(living=None),draft={})))
            self.assertEqual(call('--repair',Path(d)/'review.json'),2)

    def test_registered_cases(self):
        cases=list(regression.SUITE.glob('*.json'))
        self.assertTrue(cases)
        for case in cases:
            data=json.loads(case.read_text())
            field,value=case.stem.split('-')
            self.assertEqual(data,regression.fixture(field,value))
            for role in ['failed','control']:
                with self.subTest(case=case.name,role=role):
                    row=data[role]
                    result=guard.decide(clean(**{field:row['value']}))
                    self.assertEqual(result['state'],row['state'])
                    if row['flag']:
                        self.assertIn(row['flag'],result['flags'])
                    else:
                        self.assertFalse(result['flags'])

    def test_feedback_is_bounded_and_deduplicated(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(regression.register('duration','no',Path(d)))
            self.assertFalse(regression.register('duration','no',Path(d)))
            with self.assertRaises(ValueError):
                regression.register('../x','no',Path(d))
            with self.assertRaises(ValueError):
                regression.register('duration','private free text',Path(d))

    def test_example_is_replayable(self):
        example=json.loads(re.search(r'\x60{3}json\n(.*)',(SKILL/'references/checks.md').read_text())[1])
        result=guard.audit(example)['summary']
        self.assertEqual((result['state'],result['first_day']),('review','2028-01-25'))


class Artifacts(unittest.TestCase):
    def test_pages_and_navigation_template(self):
        page=make_slides.render({'action':'X'})
        self.assertEqual(page.count('<section '),6)
        self.assertEqual(page.count('Not provided'),5)
        self.assertIn('<p>X</p>',page)
        self.assertNotIn('@@',page)
        self.assertNotIn('src=',page)
        self.assertIn('Study goal',make_slides.render({'lang':'en'}))
        self.assertIn('Chưa có dữ liệu',make_slides.render({'lang':'vi'}))

    def test_untrusted_slide_fields(self):
        page=make_slides.render({'goal':'</p><script>1</script>@@next@@'})
        self.assertIn('&lt;script&gt;1&lt;/script&gt;@@next@@',page)
        self.assertEqual(page.count('<script>'),1)
        for item in [{'name':'x'},{'lang':'" onclick='},{'goal':7},{'labels':['x']}]:
            with self.assertRaises(ValueError):
                make_slides.render(item)

    def test_reference_integrity_and_size(self):
        entry=(SKILL/'SKILL.md').read_text()
        self.assertLess(len(entry.encode()),5000)
        self.assertTrue(entry.startswith('---\nname: scholarhelm\ndescription: '))
        for ref in (SKILL/'references').glob('*.md'):
            self.assertIn('references/'+ref.name,entry)
        for md in SKILL.rglob('*.md'):
            for link in re.findall(r'\]\(([^#)]+)',md.read_text()):
                if not link.startswith('https://'):
                    self.assertTrue((md.parent/link).is_file(),link)

    def test_coverage_ids(self):
        with tempfile.TemporaryDirectory() as d:
            file=Path(d)/'codes'
            file.write_text('B1\nB1\n B2 \nb2\n')
            result=lists.compare(lists.read_list(file),{'B2':1})
            self.assertEqual(result['left']['duplicates'],{'B1':2})
            self.assertEqual(result['only_left'],['B1','b2'])
            file.write_text('\n')
            with self.assertRaises(ValueError):
                lists.read_list(file)


def event(day,state,source='official',test='pass'):
    return f'## 2028-01-0{day} | cycle-rule | {state} | {source} | {test}\n'+'- **Test** example\n'*5


class Learning(unittest.TestCase):
    def test_no_unverified_activation(self):
        for data in [event(1,'active','hypothesis'),event(2,'active',test='fail')]:
            with self.assertRaises(ValueError):
                log.review(log.SIGNATURE,data)

    def test_pause_after_reactivation(self):
        history=log.SIGNATURE+'\n'+event(1,'active')+event(2,'paused',test='fail')+event(3,'active')
        current,additions=log.review(history,event(4,'paused',test='fail'))
        self.assertEqual(current['cycle-rule'][2],'paused')
        self.assertEqual(len(additions),1)

    def test_duplicate_is_noop(self):
        history=log.SIGNATURE+'\n'+event(1,'trial')
        self.assertFalse(log.review(history,event(2,'trial'))[1])

    def test_retired_or_backdated(self):
        history=log.SIGNATURE+'\n'+event(3,'retired')
        for new in [event(4,'active'),event(2,'trial')]:
            with self.assertRaises(ValueError):
                log.review(history,new)
