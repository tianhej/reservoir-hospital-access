# Access to Hospital Care by Ferry: What Travel Time Thresholds Miss in China’s Rural Reservoir Communities

Run `python3 reproduce.py` from this directory for the primary analysis with Python 3.8 or later. Only the standard library is required. The analysis starts from modelled journeys to general hospitals in 12 reservoir areas in China.

## Main results

- Of 2,858,910 residents with estimated road times, 343,787 lived more than an hour from hospital by road.
- All 7,405 residents with faster journeys initially needed more than an hour. They saved an average of 23.4 minutes per one-way trip. The gap in mean travel time between the two original groups fell from 43.07 to 42.57 minutes.
- Among beneficiaries, 55.7% still needed more than an hour and accounted for 40.2% of all time saved.
- In 17 of the 26 communities with faster journeys, one-hour coverage was unchanged. These 17 communities accounted for 88 cells with faster journeys, 3,238 beneficiaries and 28.6% of all time saved.

The paired coverage gain is 3,281 residents in 34 cells. A further cell with about five residents has a journey within an hour with ferries but no road baseline. The expanded count of 3,286 includes this cell.

## Data

`data/beneficiary_cells.csv` links all 140 cells with shorter journeys to Table S2. journey_row counts data rows of journeys.csv.gz starting at 1, excluding the header. Blank study_unit_id values indicate eight cells outside the community analysis. They still contribute to the population and time denominators.

Each of the 38,763 rows in data/journeys.csv.gz represents one inhabited rural grid cell. Population is its estimated 2020 count (WorldPop); road_min and multimodal_min are reference journey times to the study hospital inventory. Empty fields indicate that routing found no path. Population weights are applied before rounding. Each boarding includes 15 minutes for waiting and transferring. Xin’anjiang segment times are apportioned from the end-to-end schedule by fare-table distance.

Reservoir IDs: 148 Xin’anjiang, 320 Wangying, 573 Tingzikou, 668 Ankang, 671 Liujiaxia, 5466 Dongjiang, 5494 Danjiangkou, 5706 Geheyan, 6072 Shuikou, 6909 Three Gorges, 24684 Lingjintan, 24733 Tankeng.

Source population: WorldPop China 2020, https://hub.worldpop.org/geodata/summary?id=29818. Road network: © OpenStreetMap contributors, https://www.openstreetmap.org/copyright. Rural classification: European Commission Joint Research Centre, https://doi.org/10.2905/A0DF7A6F-49DE-46EA-9BDE-563437A6E2BA.

## Secondary analysis of hospital access by water separation

Run `python3 water_separation.py` for the two panels of Table S1h. The script uses only the standard library. In `data/water_separation.csv.gz`, journey_row indexes journeys.csv.gz from 1. direct_m is the straight-line distance from the cell centre to the nearest site in that area's inventory. water_m is the cumulative length of that line within the mapped reservoir. The primary classification requires more than 0.01 m to exclude point contacts. same_m is road distance to that same site including access links, blank when unavailable. These derived distances use the original local projections and road networks. They are separate from the fastest travel times to any eligible hospital.

For the column order, see S1h Access and S1h Detours in the supplementary workbook. The final column of the first panel divides the proportion benefiting among separated residents by the corresponding proportion among other residents. Undefined ratios are printed as None.

The first panel restricts the comparison to residents over 60 minutes from hospital by road. The second uses all cells with a road distance to the geographically nearest hospital, comparing population-weighted excess road distance within reservoir and direct-distance bands. Only bands containing both groups contribute. Both groups receive the same weights based on the separated population in those bands. These comparisons are descriptive.

Across residents needing over an hour by road, 62.5% were separated by water from the geographically nearest hospital, compared with 96.5% of beneficiaries. The proportions benefiting in the two groups were 3.32% and 0.20%. The unadjusted ratio using unrounded estimates was 16.7 overall and 5.8 excluding Three Gorges. Mean excess road distance to the geographically nearest site differed by 4.5 km after standardisation. The files support recalculation from derived distances. Raw maps, the original routing graph and a GIS overlay pipeline are outside this package.

## Hospitals and documented services

Run `python3 hospital_profiles.py` to summarise Table 1 from `data/hospital_profiles.csv` (Table S3), `data/hospital_sources.csv` (source index) and `data/site_counts.csv` (Table S1f). The script checks that positive service entries have a source. This check does not independently verify web pages. Hospital names are in Chinese to facilitate matching. A single hospital (ID 21) appears in two areas. Count it once overall. Site counts include separate campuses.

The profiles cover hospitals nearest by road distance to at least one inhabited cell. This definition differs from the straight-line definition in Table S1h. Reported beds use different years and definitions, including the proposed count for ID 62. Unconfirmed documentation does not establish that a service was unavailable. The profiles do not determine travel times.
