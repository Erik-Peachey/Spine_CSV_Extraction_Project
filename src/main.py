import pandas as pd
import spine

file = input("Input File Path: ")
print(file)

#Depth of the slice in microns
voxel_depth = 0.8901461

df = pd.read_csv(file)
#extract spine IDs
df['Spine_ID'] = df['Label'].str.extract(r'(S\d+)')

grouped_data = df.groupby('Spine_ID')

spines = []

#Create new spine object for each unique spine in the csv
for spine_id, group_df in grouped_data:
    # Create the spine
    new_spine = spine.Spine(spine_id)
    spines.append(new_spine)

#Ensure the spines are sorted by label for easy indexing
list.sort(spines, key = lambda Spine: Spine.label)
#NMDA IntDens. - C1/3
#AMPA IntDens. - C2/3
for row in df.itertuples():
    index = int(row.Spine_ID[1:]) - 1
    if row.Label.split(':')[3][0] == '1': #if the channel is NMDA
        spines[index].nmda += row.IntDen
    elif row.Label.split(':')[3][0] == '2': #if the channel is AMPA
        spines[index].ampa += row.IntDen
    else: #Calculate volume if GFP, avoids triplication of volume
        spines[index].volume += (row.Area * voxel_depth)
    

for s in spines:
    s.calculateRatio()
    print(s)
