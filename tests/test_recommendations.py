from pathlib import Path
import sys
import unittest
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/'skills/scholarhelm/scripts'))
from guard import recommendations
from make_slides import render


class AwardDetails(unittest.TestCase):
    def test_unknowns_and_separate_awards(self):
        first = dict(name='Sample A', amount='USD 800/month for 12 months',
                     coverage='Housing', self_pay='Travel', deadline='1 May 2030 UTC')
        second = dict(name='Sample B', amount=None, coverage='50% tuition', deadline=' ')
        rows = recommendations([first, second])
        self.assertEqual(rows[0], first)
        self.assertEqual(rows[1], dict(name='Sample B', amount='Unverified',
            coverage='50% tuition', self_pay='Unverified', deadline='Unverified'))
        page = render(dict(awards=[first, second]))
        self.assertIn('You pay: Travel\nDeadline: 1 May 2030 UTC', page)
        self.assertIn('Scholarship: Sample B\nFunding: Unverified', page)
        self.assertIn('You pay: Unverified\nDeadline: Unverified', page)

    def test_unnamed_lead(self):
        with self.assertRaises(ValueError):
            recommendations([dict(amount='USD 100')])

    def test_translated_report(self):
        page = render(dict(lang='vi', awards=[dict(name='A & B')],
            award_labels=['Quỹ','Mức','Chi trả','Tự trả','Hạn'], unknown='Chưa rõ'))
        self.assertIn('Quỹ: A &amp; B', page)
        self.assertIn('Hạn: Chưa rõ', page)

    def test_all_formats(self):
        texts = [(root/'ScholarHelm.txt').read_text()]
        for kind, base in [('plugin','skills/scholarhelm/'),('skill','scholarhelm/')]:
            with ZipFile(root/'packages'/f'ScholarHelm-{kind}.zip') as z:
                for file in ['SKILL.md','references/notifications.md','references/slides.md','references/checks.md']:
                    texts.append(z.read(base+file).decode())
        for text in texts:
            for term in ('official name','funding amount','coverage','out-of-pocket costs','deadline','Mark unknowns'):
                self.assertIn(term, text)

class FirstReply(unittest.TestCase):
    def setUp(self):
        self.row = dict(sources={k:'https://example.org/'+k for k in
            'guide benefits admissions programme award portal'.split()},
            amount='NT$18,000/month',amount_source='https://example.org/benefits',
            deadlines=[dict(step='award',date='2027-03-31',source='award')])

    def check_row(self):
        from guard import evidence_check
        return evidence_check(self.row)

    def test_rate_requires_source(self):
        self.assertFalse(self.check_row()['missing'])
        self.row['amount']='monthly allowance'
        self.assertTrue(self.check_row()['missing'])
        self.row.update(amount='THB 1.1 million total',amount_source=None)
        self.assertTrue(self.check_row()['missing'])

    def test_partial_sources(self):
        del self.row['sources']['admissions']
        self.assertIn('admissions',self.check_row()['missing'])

    def test_same_cutoff_disagrees(self):
        self.row['deadlines'].extend([dict(step='Award',date='2027-02-28',source='admissions'),
                                     dict(step='award',date='2027-03-31',source='portal')])
        r=self.check_row()
        self.assertEqual(r['planning_only'],{'award':'2027-02-28'})
        self.assertEqual(len(r['conflicts']['award']),2)

    def test_separate_applications(self):
        self.row['deadlines'].append(dict(step='admission',date='2027-03-09',source='portal'))
        self.assertFalse(self.check_row()['conflicts'])
