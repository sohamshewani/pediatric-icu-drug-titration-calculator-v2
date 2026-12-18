# src/run_calculator.py

from src.input_validation import InputValidation
from src.drug_database import DrugDatabase
from src.dosage_calculator import DosageCalculator
from src.interaction_validator import InteractionValidator
from src.output import Output


def main():
    # Initialize validation and database
    input_validation = InputValidation()
    drug_database = DrugDatabase()
    dosage_calculator = DosageCalculator(input_validation, drug_database)
    interaction_validator = InteractionValidator(input_validation, drug_database)

    # Get patient data
    patient_data = {'age': 5, 'medications': ['drug1', 'drug2']}
    drug_name = 'drug1'
    desired_dosage = 2.5

    # Calculate dosage and validate interactions
    dosage = dosage_calculator.calculate_dosage(patient_data, drug_name, desired_dosage)
    is_safe = interaction_validator.validate_interactions(patient_data, drug_name)

    # Create output object
    output = Output(dosage, is_safe)

    # Display the output
    output.display()

if __name__ == '__main__':
    main()