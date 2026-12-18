# tests/test_drug_database.py
import unittest
from src.drug_database import DrugDatabase


class TestDrugDatabase(unittest.TestCase):
    def setUp(self):
        self.drug_database = DrugDatabase()

    def test_get_drug_properties(self):
        # Test getting drug properties
        pass

    def test_check_interactions(self):
        # Test checking interactions
        pass

if __name__ == '__main__':
    unittest.main()