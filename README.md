# Spine_CSV_Extraction_Project

A Python script that turns raw per-slice, per-channel ImageJ ROI measurements into one row of totals per dendritic spine, including its NMDA-to-AMPA signal ratio.

## The problem

ImageJ exports one row per ROI per z-slice per fluorescence channel. For a single dendrite with a dozen spines imaged across dozens of z-slices and 3 channels, that's hundreds of rows that need to be grouped back into "one spine = one set of totals" before any analysis can happen. The manual workflow consumed hours, this script performs the same task in under 10 seconds.

## Label format

Each row's `Label` column looks like:

```
Composite:S1_2:c:3/3 z:5/45 - GM12FLR GFP 10 -4ug A1 4-2 ug N1 4-2 ug  #1
```

- `S1_2` — spine **1**, z-slice **2**. A labelled spine spans multiple z-slices The script sums every slice sharing a spine number into one total for that spine.
- `c:3/3` — channel **3 of 3** for this row. Channel 1 is read as NMDA, channel 2 as AMPA, and channel 3 as the structural fill channel used for volume.

The spine number is extracted by matching the first `S<digits>` pattern anywhere in the label, so **each input CSV should contain a single dendrite/image**. See [Limitations](#limitations) below for why that matters.

## Input format

A CSV with (at least) these columns, as exported by ImageJ's ROI measurement tool:

| Column | Used for |
|---|---|
| `Label` | Spine ID and channel, parsed as described above |
| `IntDen` | Summed into NMDA or AMPA totals, depending on channel |
| `Area` | Multiplied by voxel depth and summed into spine volume (channel 3 rows only) |

An example file is included at `Sample Data/Sample 3 Measured Spines.csv`.

## How to run

Requires Python 3 and [pandas](https://pandas.pydata.org/).

```
python src/main.py
```

You'll be prompted for the input CSV path. The script writes its output next to the input file as `<input_name>_processed.csv`.

## Output format

| Column | Meaning |
|---|---|
| `Spine_ID` | e.g. `S1`, `S2`, ... |
| `Volume` | Summed `Area` × voxel depth across that spine's channel-3 rows |
| `NMDA` | Summed channel-1 intensity (`IntDen`) |
| `AMPA` | Summed channel-2 intensity (`IntDen`) |
| `Ratio` | `NMDA / AMPA` |

`Ratio` is an **NMDA-to-AMPA signal ratio** — based on fluorescence intensity, not a direct count of receptors.

## Limitations

- **One dendrite per CSV is assumed.** The spine ID is matched anywhere in the `Label` string without regard to which image or dendrite it came from. If a single CSV contains two dendrites that each have their own "S1", those two spines will be quietly merged into one. If you ever combine exports from multiple dendrites into one file, group by image name and spine ID first.
- **Image filenames are not excluded from ID matching.** If a filename embedded in the label happens to contain something like "S7", every row in that file would be read as spine S7. Check that your file/image names don't accidentally match the `S<digits>` pattern.
- **A row with no parseable spine ID (no `S<digits>` in its label) will crash the script.**
- **Voxel depth is a hardcoded constant** in `main.py` rather than a configurable input — if your imaging settings differ, you'll need to edit the script directly.

## Status

This was the first script written after joining the lab, and it's since become the first stage of a larger, still-in-progress analysis pipeline. The part that's still unsolved: here, a person decides by hand which ROIs belong to the same spine (via the `S1_1`, `S1_2`, ... naming); doing that grouping automatically is the problem the rest of the pipeline is working toward.
