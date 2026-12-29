import unittest
from tools.alerts import evaluate


class Alerts(unittest.TestCase):
    profile = dict(degree='B',destination='X',citizenship='Y',field='arts',intake='2031',
                   required=['tuition','living','duration'])
    award = dict(profile,kind='award',verified=True,source='https://example.org',eligible=True,
                 open=True,tuition=True,living=True,duration=True,issuer='F',award='A',school='S',
                 programme='P',route='R',deadline='2031-01-01',terms='annual review')

    def test_unverified_or_partial(self):
        for key,value,expected in [('kind','form','reference'),('verified',False,'review'),
                ('eligible',None,'review'),('degree','D','outside'),('living',False,'outside'),
                ('duration',None,'review'),('citizenship','Z','outside')]:
            self.assertEqual(evaluate(dict(self.award,**{key:value}),self.profile,set())[0],expected)

    def test_suppress_repeat_and_allow_new_date(self):
        result,key=evaluate(self.award,self.profile,set())
        self.assertEqual(result,'notify')
        self.assertEqual(evaluate(self.award,self.profile,{key})[0],'duplicate')
        self.assertEqual(evaluate(dict(self.award,deadline='2031-02-01'),self.profile,{key})[0],'notify')
