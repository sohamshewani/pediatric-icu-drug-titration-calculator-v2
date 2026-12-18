# src/dosage_calculator.py

from src.input_validation import InputValidation
from src.drug_database import DrugDatabase


class DosageCalculator:
    def __init__(self, input_validation: InputValidation, drug_database: DrugDatabase):
        self.input_validation = input_validation
        self.drug_database = drug_database

    def calculate_dosage(self, patient_data, drug_name, desired_dosage):
        # Validate and prepare data
        validated_data = self.input_validation.validate_patient_data(patient_data)
        validated_dosage = self.input_validation.validate_dosage(desired_dosage, drug_name)
        validated_age = self.input_validation.validate_patient_age(validated_data['age'])

        if not validated_dosage or not validated_age:
            return None

        # Calculate dosage based on validated data
        drug_properties = self.drug_database.get_drug_properties(drug_name)
        if not drug_properties:
            raise ValueError(f'Drug {drug_name} not found in the database.')

        # Example: Calculate based on age
        dosage = drug_properties['dosage'] * validated_age / 100
        return dosage
