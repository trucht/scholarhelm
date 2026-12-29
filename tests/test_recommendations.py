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
