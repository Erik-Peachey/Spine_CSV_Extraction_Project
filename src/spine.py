
class Spine:
    def __init__(self, label):
        self.label = label

    def __str__(self):
        return f"Label: {self.label} Volume: {self.volume} Intensity Density: {self.intensityDensity} NMDA: {self.nmda} AMPA: {self.ampa}"
    
    label = ""
    volume = 0.0
    intensityDensity = 0
    nmda = 0
    ampa = 0