# California Solar Energy Analysis

## Project Overview

This project analyzes solar radiation patterns across six cities in California using real-world climate data from NASA POWER.

The goal is to explore geographic and seasonal variations in solar radiation and identify locations with potentially favorable solar energy conditions.

## Cities Analyzed

- San Diego
- Los Angeles
- San Francisco
- Sacramento
- Fresno
- Bakersfield

## Data Source

Data was collected from the [NASA POWER Project](https://power.larc.nasa.gov/).

The analysis uses daily measurements for 2025, including:

- All Sky Surface Shortwave Downward Irradiance (solar radiation).
- Temperature at 2 meters.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Requests
- Scikit-learn

## Project Methodology

1. Retrieve daily climate data from the NASA POWER API.
2. Clean and organize the dataset using Pandas.
3. Calculate descriptive statistics for each city.
4. Compare average solar radiation across locations.
5. Analyze monthly solar radiation trends.
6. Examine seasonal variations.
7. Export processed datasets and visualizations.

## Key Analyses

- Geographic comparison of solar radiation.
- Monthly solar radiation trends.
- Descriptive statistical analysis.
- Seasonal solar radiation patterns.

## Project Outputs

The project generates CSV datasets and visualizations, including:

- Solar radiation comparison across cities.
- Monthly solar radiation trends.
- City-level summary statistics.
- Seasonal analysis.
- Descriptive statistical results.

## Project Structure

```text
california-solar-energy-analysis/
│
├── data/
│   ├── california_solar_data_2025.csv
│   ├── solar_city_summary.csv
│   ├── monthly_solar_analysis.csv
│   ├── solar_statistical_analysis.csv
│   ├── solar_seasonal_analysis.csv
│   ├── monthly_solar_trends.png
│   └── solar_radiation_comparison.png
│
├── solar_data.py
├── requirements.txt
└── README.md
```

## Project Status

Initial data collection, statistical analysis, seasonal analysis, and visualization have been completed.

Further work may include correlation analysis, machine learning applications, and solar energy potential assessment.

## Author

Data Analytics Portfolio Project