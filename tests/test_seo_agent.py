import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestSeoAgent(unittest.TestCase):
    def test_imports(self):
        import seo_agent
        self.assertTrue(hasattr(seo_agent, 'load_competitors'))
        self.assertTrue(hasattr(seo_agent, 'generate_seo_strategy'))

if __name__ == '__main__':
    unittest.main()
