import pandas as pd
import spine

file = input("Input File Path: ")
print(f"Processing: {file}")

voxel_depth = 0.8901461

df = pd.read_csv(file)
# expand=False returns a Series instead of a DataFrame, which is cleaner
df['Spine_ID'] = df['Label'].str.extract(r'(S\d+)', expand=False)

# Dictionary to hold Spine objects: {"S1": Spine("S1"), "S2": Spine("S2")...}
spines = {}

for row in df.itertuples():
    spine_id = row.Spine_ID
    
    # If we haven't seen this spine yet, create it
    if spine_id not in spines:
        spines[spine_id] = spine.Spine(spine_id)
        
    current_spine = spines[spine_id]
    
    # Extract channel identifier once per row
    channel = row.Label.split(':')[3][0]
    
    if channel == '1': # NMDA
        current_spine.nmda += row.IntDen
    elif channel == '2': # AMPA
        current_spine.ampa += row.IntDen
    else: # Volume
        current_spine.volume += (row.Area * voxel_depth)

# Calculate ratios and print
# Sorting the dictionary keys logically (e.g., S1, S2, ..., S10) before printing
for spine_id in sorted(spines.keys(), key=lambda x: int(x[1:])):
    s = spines[spine_id]
    s.calculateRatio()
    print(s)