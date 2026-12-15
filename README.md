# Passenger Ferries and Hospital Access in Rural Reservoir Communities in China

Run `python3 reproduce.py` from this directory with Python 3.8 or later. Only the standard library is required. The analysis starts from modelled journeys to general hospitals in 12 reservoir areas in China.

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
