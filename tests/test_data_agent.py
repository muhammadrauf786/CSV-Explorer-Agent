import unittest
import sys
import os
import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestDataAgent(unittest.TestCase):
    def test_imports(self):
        import data_agent
        self.assertTrue(hasattr(data_agent, 'extract_schema'))
        self.assertTrue(hasattr(data_agent, 'generate_pandas_script'))

if __name__ == '__main__':
    unittest.main()
