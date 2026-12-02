# Smart City Traffic Congestion & Road Safety Analytics

An end-to-end data analytics project focused on understanding urban traffic patterns, congestion indicators, and road safety trends using Chicago traffic data.

## Project Overview

This project analyzes traffic crashes, vehicle traffic counts, historical weather, and congestion estimates in Chicago, Illinois, USA.

The objective is to identify traffic patterns, understand crash concentration, examine weather and congestion associations, and communicate findings through an interactive Power BI dashboard.

The project combines Python-based data processing, exploratory data analysis, machine learning experiments, K-Means clustering, and business intelligence visualization.

## Project Objectives

- Analyze historical traffic crash patterns.
- Identify peak-hour and weekday/weekend accident trends.
- Examine road-level crash concentration.
- Analyze traffic volume and estimated congestion indicators.
- Explore associations between weather conditions and accidents.
- Perform retrospective crash severity classification.
- Segment streets using K-Means clustering.
- Develop an interactive three-page Power BI dashboard.

## Data Sources

The project uses four main data sources:

1. Chicago Traffic Crashes
2. Average Daily Traffic Counts
3. Open-Meteo Historical Weather
4. Traffic Tracker Historical Congestion Estimates by Segment

**Study area:** Chicago, Illinois, USA.

**Common aligned analysis period:** June 11, 2024 – April 30, 2026.

The original datasets cover different periods and levels of detail. Data preparation and date alignment were performed before combined analysis.

Refer to `raw_dataset_sources.txt` for source information.

## Technology Stack

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Machine Learning:** Scikit-learn
- **Visualization:** Matplotlib, Seaborn
- **Notebook:** Jupyter Notebook
- **Business Intelligence:** Microsoft Power BI
- **Presentation and Reporting:** Python, python-docx, python-pptx

## Project Workflow

1. Data collection and source inspection
2. Data cleaning and validation
3. Feature engineering
4. Exploratory data analysis
5. KPI generation
6. Traffic and congestion analysis
7. Road-level crash analysis
8. Weather and correlation analysis
9. Crash severity classification
10. K-Means street segmentation
11. Power BI dashboard development
12. Final report and presentation preparation

## Key Findings

- Total crash records analyzed: **1,117,933**
- Total injuries recorded: **225,093**
- Total fatal injuries: **1,261**
- Peak-hour crashes: **396,001 (35.42%)**
- Average posted speed limit: **28.42 mph**
- Western Avenue recorded the highest crash count among the analyzed streets.
- Friday recorded the highest crash count by weekday.

These are descriptive findings from the analyzed dataset and should not be interpreted as exposure-adjusted road safety rankings.

## Machine Learning – Crash Severity Classification

A Naive Bayes classification experiment was conducted to classify recorded crash outcomes into severe and non-severe categories.

Two experiments were evaluated:

| Metric | Baseline | Balanced-prior model |
|---|---:|---:|
| Accuracy | 98.27% | 69.15% |
| Severe precision | 18.75% | 3.95% |
| Severe recall | 0.74% | 74.07% |
| Severe F1-score | 1.43% | 7.50% |

The balanced-prior experiment improved severe-class recall but produced many false-positive severe predictions.

**Important:** This is retrospective crash-severity classification, not a live traffic prediction system or a pre-crash warning model. The model is experimental and not operationally ready.

## K-Means – Street Segmentation

K-Means clustering was used to group streets based on:

- Crash count
- Total injuries
- Total fatalities

The selected configuration was **K = 2**, with a silhouette score of **0.932591**.

| Crash-burden group | Streets | Average crashes |
|---|---:|---:|
| Group 1 | 1,645 | 411.32 |
| Group 2 | 36 | 12,258.56 |

These groups represent exploratory crash-burden patterns. They are not official road-risk classifications or future crash predictions.

## Power BI Dashboard

The interactive dashboard contains three pages:

### Page 1 – Traffic & Congestion Analysis
- Traffic and congestion KPI cards
- Daily vehicle traffic analysis
- Slowest street comparison
- Accident trend and hourly accident analysis
- Year, road direction, road name, and time-period slicers

### Page 2 – Road Safety Analysis
- Accident hotspot ranking
- Accident severity distribution
- Daily and monthly accident trends
- Severity, time-period, year, and street slicers

### Page 3 – Prediction & Segmentation
- Machine learning and segmentation KPIs
- Cluster-wise street count
- Average crash count by cluster
- Silhouette score comparison
- Street-level K-Means cluster table
- Year and crash-burden group slicers

## Repository Structure

```text
SMART_CITY_TRAFFIC_ANALYTICS/
│
├── data/
│   ├── raw/
│   └── processed/
│       ├── aligned/
│       ├── traffic_safety_kpis.csv
│       ├── dashboard_vehicle_traffic.csv
│       ├── road_risk_analysis.csv
│       ├── street_kmeans_clusters.csv
│       ├── kmeans_cluster_summary.csv
│       └── kmeans_evaluation.csv
│
├── reports/
│   ├── ml_model_results.txt
│   ├── ml_balanced_results.txt
│   └── project_summary.txt
│
├── src/
│   └── Python analysis and processing scripts
│
├── notebooks/
│   └── Smart_City_Traffic_Safety_Analysis.ipynb
├── Smart_City_Traffic_Analytics.pbix
├── Smart_City_Traffic_Safety_Analysis_Final_Report.docx
├── Smart_City_Traffic_Analytics_Presentation.pptx
├── raw_dataset_sources.txt
├── create_final_report.py
├── create_final_presentation.py
├── .gitignore
└── .gitattributes
```

Raw datasets and large intermediate files are kept outside the GitHub submission through `.gitignore`. The final Power BI report is configured for Git LFS.

## Important Limitations

- Crash counts are not adjusted for road length or vehicle exposure.
- Traffic counts represent rolling segment-level averages, not unique citywide vehicle totals.
- Posted speed limits are not measured vehicle speeds.
- Congestion speed and travel time are estimates.
- A formal capacity-based congestion index could not be calculated because road capacity data was unavailable.
- Weather and traffic data have different coverage periods.
- Correlation does not establish causation.
- K-Means groups represent crash burden, not official safety categories.
- The severity classification model has low severe-class precision and is not suitable for operational deployment.

## How to Explore the Project

1. Open `notebooks/Smart_City_Traffic_Safety_Analysis.ipynb` to explore the Python analysis.
2. Review the processed datasets in `data/processed/`.
3. Open `Smart_City_Traffic_Analytics.pbix` using Power BI Desktop.
4. Refer to the final report and presentation for methodology, findings, and recommendations.

## Project Deliverables

- Python data processing and analysis scripts
- Jupyter Notebook
- Processed analytical datasets
- Interactive Power BI dashboard
- Final project report
- Project presentation

## Conclusion

This project demonstrates an end-to-end smart city analytics workflow that integrates traffic, congestion, weather, and road safety data to support historical analysis and data-driven urban mobility insights.

**Project domain:** Smart City | Traffic Analytics | Road Safety | Data Science | Business Intelligence