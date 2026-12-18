# src/interaction_validator.py

from src.input_validation import InputValidation
from src.drug_database import DrugDatabase


class InteractionValidator:
    def __init__(self, input_validation: InputValidation, drug_database: DrugDatabase):
        self.input_validation = input_validation
        self.drug_database = drug_database

    def validate_interactions(self, patient_data, drug_name):
        # Validate interactions
        validated_data = self.input_validation.validate_patient_data(patient_data)
        interactions = self.drug_database.check_interactions(drug_name)

        if not interactions:
            return True

        for interaction in interactions:
            if interaction in validated_data['medications']:
                return False
        return True
