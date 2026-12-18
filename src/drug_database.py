# src/drug_database.py

class DrugDatabase:
    def __init__(self):
        self.drugs = {
            'drug1': {'dosage': 0.5, 'interactions': ['drug2']},
            'drug2': {'dosage': 1.0, 'interactions': []},
            # Add more drugs and their properties
        }

    def get_drug_properties(self, drug_name):
        return self.drugs.get(drug_name, None)

    def check_interactions(self, drug_name):
        return self.drugs[drug_name]['interactions'] if drug_name in self.drugs else []
