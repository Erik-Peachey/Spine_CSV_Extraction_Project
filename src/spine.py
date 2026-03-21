
class Spine:
    def __init__(self, label):
        self.label = label

    def __str__(self):
        return f"Label: {self.label} Volume: {self.volume} NMDA: {self.nmda} AMPA: {self.ampa} Ratio: {self.ratio}"

    def calculateRatio(self):
        self.ratio = self.nmda / self.ampa
    
    label = ""
    volume = 0.0
    ratio = 0
    nmda = 0
    ampa = 0