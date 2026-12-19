# SpaceX Falcon 9 Capstone — supplemental evidence pack

This pack supplements the presentation with SQL, a Folium HTML map, a Dash app script, model results, and visual assets.

## Important provenance notes
- The 90-row excerpt and classifier metrics correspond to the published IBM Skills Network Machine Learning Prediction lab workflow (80/20 split, random_state=2, cv=10). The hold-out set has 18 records.
- The SQL result figures are from the IBM EDA-with-SQL lab extract (a different, 101-record scraped table). Do not combine its counts with the 90-row ML table.
- Site success rates are transcribed from the IBM EDA visualization lab.
- GitHub URL must be created in the learner's own account; no personal repository URL was provided.

## Run the Dash app
1. Install: `pip install dash plotly pandas`
2. Download `spacex_launch_dash.csv` from the IBM Skills Network Dash lab and place it beside `spacex_dash_app.py`.
3. Run: `python spacex_dash_app.py`
4. Open the local URL printed by Dash.

## Folium map
Open `SpaceX_Folium_Launch_Sites.html` in a browser. Map tiles need internet access.

## SQL
Run `spacex_eda_queries.sql` against the IBM lab `SPACEXTBL` table.

## Sources
- IBM Machine Learning Prediction lab: https://sentinel-1.github.io/IBM-Applied-Data-Science-Capstone/Machine%20Learning%20Prediction%20lab/
- IBM EDA with Visualization lab: https://sentinel-1.github.io/IBM-Applied-Data-Science-Capstone/EDA%20with%20Visualization%20lab/
- IBM EDA with SQL lab: https://sentinel-1.github.io/IBM-Applied-Data-Science-Capstone/EDA%20with%20SQL%20lab/
