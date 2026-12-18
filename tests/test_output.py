# tests/test_output.py
import unittest
from src.output import Output


class TestOutput(unittest.TestCase):
    def setUp(self):
        self.output = Output(10.0, True)

    def test_display(self):
        # Test output display
        pass

if __name__ == '__main__':
    unittest.main()