# SpaceX Falcon 9 Landing Prediction

This project explores Falcon 9 launch records to understand the factors associated with first-stage landing outcomes. It covers data collection, cleaning, exploratory analysis, interactive maps, a dashboard, and classification models.

The work follows the IBM Applied Data Science Capstone labs and uses the historical datasets provided for the course.

## What's in the repository

| Folder or file | Contents |
| --- | --- |
| [`notebooks/`](notebooks/) | Seven completed labs: API data collection, web scraping, data wrangling, SQL analysis, visual analysis, Folium maps, and machine learning |
| [`data/`](data/) | Historical launch datasets and supporting API records |
| [`results/`](results/) | EDA charts, interactive HTML visualizations, maps, and model results |
| [`spacex_dash_app.py`](spacex_dash_app.py) | Interactive Plotly Dash dashboard |
| [`audit/`](audit/) | Additional data checks, experiment results, and supporting calculations |

## Main findings

- In the 90-launch dataset used for landing prediction, 60 outcomes are labelled successful (66.7%). The course definition includes successful ocean landings.
- Logistic regression, SVM, decision tree, and KNN each correctly classified 15 of the 18 held-out examples (83.3%).
- The decision tree had the highest average cross-validation accuracy (87.7%), although all four methods tied on the test set.

The SQL exercises use a separate 101-row dataset. The mapping and dashboard exercises use a 56-row dataset, so their counts should not be combined directly with the machine-learning results.

## Run the dashboard

From the project folder, install the dependencies and start the app:

```bash
python -m pip install -r requirements.txt
python spacex_dash_app.py
```

Then open <http://127.0.0.1:8050> in your browser. The dashboard needs the included `data/spacex_launch_dash.csv` file.

## Course resources

The notebooks retain the original IBM Skills Network instructions and credits. The analyses use historical course snapshots rather than live launch data.
