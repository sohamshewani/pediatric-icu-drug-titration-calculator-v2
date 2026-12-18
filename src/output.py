# src/output.py

class Output:
    def __init__(self, dosage, is_safe):
        self.dosage = dosage
        self.is_safe = is_safe

    def display(self):
        if self.is_safe:
            print(f'Safe dosage: {self.dosage} mg')
        else:
            print(f'Dosage unsafe due to interactions.')