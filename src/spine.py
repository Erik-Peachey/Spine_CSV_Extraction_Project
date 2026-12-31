from pandas import NA

class Spine:
    def __init__(self, label):
        self.label = label
        # Initialize attributes as instance variables
        self.volume = 0.0
        self.ratio = 0.0
        self.nmda = 0.0
        self.ampa = 0.0

    def __str__(self):
        # Formatting floats to 4 decimal places for cleaner output
        return f"Label: {self.label} | Volume: {self.volume:.4f} | NMDA: {self.nmda:.4f} | AMPA: {self.ampa:.4f} | Ratio: {self.ratio:.4f}"

    def calculateRatio(self):
        # Prevent division by zero if AMPA channels aren't found
        if self.ampa != 0:
            self.ratio = self.nmda / self.ampa
        else:
            self.ratio = NA