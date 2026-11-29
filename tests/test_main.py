import unittest
from main import scrub
class NotebookTests(unittest.TestCase):
    def test_clears_code_outputs(self):
        n={'cells':[{'cell_type':'code','outputs':[{'output_type':'stream'}],'execution_count':3,'metadata':{}}]}
        out,count=scrub(n); self.assertEqual(out['cells'][0]['outputs'],[]); self.assertIsNone(out['cells'][0]['execution_count']); self.assertEqual(count,1)
    def test_preserves_markdown(self):
        n={'cells':[{'cell_type':'markdown','source':['hello']}]}; out,_=scrub(n); self.assertEqual(out['cells'][0]['source'],['hello'])
if __name__=='__main__': unittest.main()
