import unittest
from tools import radar


class Radar(unittest.TestCase):
    url = radar.sources()['sophia']

    def scan(self, text, old=None):
        html = '<p>'+'Scholarship information '*12+'</p>'+text
        def read(url):
            return radar.snapshot(url,html.encode(),'text/html')
        state,rows = radar.check({'sophia':self.url},old or {},'today',read)
        return state,rows[0]

    def test_baseline_and_noise(self):
        old,row = self.scan('<script>1</script>')
        self.assertEqual(row['status'],'baseline')
        self.assertFalse(row['added_links'])
        self.assertEqual(self.scan('<script>2</script>',old)[1]['status'],'unchanged')

    def test_update_and_duplicate(self):
        old,_ = self.scan('Apply in January')
        html = 'Apply in February'+2*'<a href="/award.pdf">Guide</a>'
        new,row = self.scan(html,old)
        self.assertEqual(row['status'],'changed')
        self.assertEqual(row['added_links'],['https://piloti.sophia.ac.jp/award.pdf'])
        self.assertEqual(self.scan(html,new)[1]['status'],'unchanged')

    def test_outage_preserves_state(self):
        old,_ = self.scan('Apply')
        state,row = self.scan('Verify you are human',old)
        self.assertEqual(row['status'],'unavailable')
        self.assertEqual(state,old)

    def test_no_external_or_signed_links(self):
        state,_ = self.scan('<a href="https://example.com/x.pdf">Guide</a><a href="/x.pdf?token=1">Guide</a>')
        self.assertEqual(state['sophia']['links'],[])

    def test_replaced_document(self):
        def pdf(b):
            return radar.snapshot(self.url,b,'application/pdf')['digest']
        self.assertNotEqual(pdf(b'%PDF-1'),pdf(b'%PDF-2'))
