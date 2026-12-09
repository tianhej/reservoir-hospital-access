# Rural hospital access across water

Replication data for Tianhe Jiang and Jie Gou. Run `python3 reproduce.py` with Python 3.8 or later. The script starts from modelled journeys and calculates the road-based group gap within each reservoir and across all cells, then the number of residents newly within one hour. Expected pooled gaps are 43.07 and 42.57 minutes. Expected coverage gain is 35 cells and approximately 3,286 residents.

Each of the 38,763 rows in data/journeys.csv.gz represents one inhabited rural grid cell. Population is its estimated 2020 count (WorldPop); road_min and multimodal_min are reference journey times to the expanded hospital list. Empty fields indicate that routing found no path. Population weights are applied before rounding. Each boarding includes 15 minutes of waiting. Xin’anjiang segment times are apportioned from the end-to-end schedule by fare-table distance.

Reservoir IDs: 148 Xin’anjiang, 320 Wangying, 573 Tingzikou, 668 Ankang, 671 Liujiaxia, 5466 Dongjiang, 5494 Danjiangkou, 5706 Geheyan, 6072 Shuikou, 6909 Three Gorges, 24684 Lingjintan, 24733 Tankeng.

The three additional CSV files contain model outputs with their original Chinese column labels: Wangying timetable alternatives, Zigui campus distances, and Zigui treatment-slot allocation scenarios for 19 village requests. Distances are in kilometres, departure windows in minutes per 180-minute cycle. These are simulated service opportunities. Raw source maps, patient information and routing software are outside the scope of this compact release.

Source population: WorldPop China 2020, https://hub.worldpop.org/geodata/summary?id=29818. Road network: © OpenStreetMap contributors, https://www.openstreetmap.org/copyright. Rural classification: European Commission Joint Research Centre, https://doi.org/10.2905/A0DF7A6F-49DE-46EA-9BDE-563437A6E2BA.
