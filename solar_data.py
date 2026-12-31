import sys

print("PYTHON INTERPRETER:", sys.executable)

import requests
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# CALIFORNIA SOLAR ENERGY ANALYSIS
# Data source: NASA POWER API
# ==========================================

BASE_URL = "https://power.larc.nasa.gov/api/temporal/daily/point"

START_DATE = "20250101"
END_DATE = "20251231"

CITIES = {
    "San Diego": {"latitude": 32.7157, "longitude": -117.1611},
    "Los Angeles": {"latitude": 34.0522, "longitude": -118.2437},
    "San Francisco": {"latitude": 37.7749, "longitude": -122.4194},
    "Sacramento": {"latitude": 38.5816, "longitude": -121.4944},
    "Fresno": {"latitude": 36.7378, "longitude": -119.7871},
    "Bakersfield": {"latitude": 35.3733, "longitude": -119.0187}
}

OUTPUT_DIR = Path("data")
OUTPUT_DIR.mkdir(exist_ok=True)


def get_solar_data(city, coordinates):

    params = {
        "parameters": "ALLSKY_SFC_SW_DWN,T2M",
        "community": "RE",
        "longitude": coordinates["longitude"],
        "latitude": coordinates["latitude"],
        "start": START_DATE,
        "end": END_DATE,
        "format": "JSON",
        "time-standard": "UTC"
    }

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=60
    )

    response.raise_for_status()

    data = response.json()

    parameters = data["properties"]["parameter"]

    df = pd.DataFrame({
        "date": pd.to_datetime(
            list(parameters["ALLSKY_SFC_SW_DWN"].keys()),
            format="%Y%m%d"
        ),
        "solar_radiation_kwh_m2_day":
            list(parameters["ALLSKY_SFC_SW_DWN"].values()),
        "temperature_c":
            list(parameters["T2M"].values())
    })

    df["city"] = city
    df["latitude"] = coordinates["latitude"]
    df["longitude"] = coordinates["longitude"]

    # NASA uses -999 for missing values
    df.replace(-999, float("nan"), inplace=True)

    return df


def main():

    all_data = []

    for city, coordinates in CITIES.items():

        print(f"Downloading data for {city}...")

        try:
            city_data = get_solar_data(city, coordinates)
            all_data.append(city_data)
            print(f"Successfully downloaded {city_data.shape[0]} records.")

        except requests.RequestException as error:
            print(f"Request failed for {city}: {error}")

        except (KeyError, ValueError) as error:
            print(f"Data processing failed for {city}: {error}")

    if not all_data:
        raise RuntimeError("No data could be downloaded.")

    final_df = pd.concat(all_data, ignore_index=True)

    # Save raw analytical dataset
    csv_path = OUTPUT_DIR / "california_solar_data_2025.csv"
    final_df.to_csv(csv_path, index=False)

    # Calculate city-level statistics
    summary = (
        final_df.groupby("city")
        .agg(
            average_daily_solar_radiation=(
                "solar_radiation_kwh_m2_day", "mean"
            ),
            average_temperature_c=("temperature_c", "mean"),
            total_daily_records=("date", "count")
        )
        .reset_index()
        .sort_values(
            by="average_daily_solar_radiation",
            ascending=False
        )
    )

    summary_path = OUTPUT_DIR / "solar_city_summary.csv"
    summary.to_csv(summary_path, index=False)

    print("\nSOLAR ENERGY ANALYSIS RESULTS")
    print("=" * 65)
    print(summary.to_string(index=False))

    # Create visualization
    plt.figure(figsize=(12, 7))

    plt.bar(
        summary["city"],
        summary["average_daily_solar_radiation"]
    )

    plt.title("Average Daily Solar Radiation - California (2025)")
    plt.xlabel("City")
    plt.ylabel("Solar Radiation (kWh/m²/day)")
    plt.xticks(rotation=30)
    plt.tight_layout()

    chart_path = OUTPUT_DIR / "solar_radiation_comparison.png"
    plt.savefig(chart_path, dpi=300)
    plt.show()

    print("\nFiles successfully generated:")
    print(csv_path)
    print(summary_path)
    print(chart_path)


    # Monthly solar radiation analysis

    final_df["month"] = final_df["date"].dt.month

    monthly_data = (
        final_df.groupby(["city", "month"])
        ["solar_radiation_kwh_m2_day"]
        .mean()
        .reset_index()
    )

    monthly_data.to_csv(
        OUTPUT_DIR / "monthly_solar_analysis.csv",
        index=False
    )
    # Advanced Statistical Analysis

    statistical_analysis = (
        final_df.groupby("city")
        ["solar_radiation_kwh_m2_day"]
        .agg(
            mean="mean",
            median="median",
            standard_deviation="std",
            minimum="min",
            maximum="max"
        )
        .reset_index()
    )

    statistical_analysis.to_csv(
        OUTPUT_DIR / "solar_statistical_analysis.csv",
        index=False
    )
    print("Statistical file saved at:", (OUTPUT_DIR / "solar_statistical_analysis.csv").resolve())
    print("File exists:", (OUTPUT_DIR / "solar_statistical_analysis.csv").exists())
    print("\nADVANCED STATISTICAL ANALYSIS")
    print("=" * 65)
    print(statistical_analysis.to_string(index=False))

    # Seasonal analysis

    final_df["season"] = final_df["month"].map({
        12: "Winter",
        1: "Winter",
        2: "Winter",
        3: "Spring",
        4: "Spring",
        5: "Spring",
        6: "Summer",
        7: "Summer",
        8: "Summer",
        9: "Fall",
        10: "Fall",
        11: "Fall"
    })

    seasonal_analysis = (
        final_df.groupby(["city", "season"])
        ["solar_radiation_kwh_m2_day"]
        .mean()
        .reset_index()
    )

    seasonal_analysis.to_csv(
        OUTPUT_DIR / "solar_seasonal_analysis.csv",
        index=False
    )

    print("\nSEASONAL SOLAR RADIATION")
    print("=" * 65)
    print(seasonal_analysis.to_string(index=False))
    # Monthly trend visualization

    plt.figure(figsize=(13, 7))

    for city in monthly_data["city"].unique():

        city_data = monthly_data[
            monthly_data["city"] == city
        ]

        plt.plot(
            city_data["month"],
            city_data["solar_radiation_kwh_m2_day"],
            marker="o",
            label=city
        )

    plt.title("Monthly Solar Radiation Trends - California (2025)")
    plt.xlabel("Month")
    plt.ylabel("Average Solar Radiation (kWh/m²/day)")
    plt.xticks(range(1, 13))
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "monthly_solar_trends.png",
        dpi=300
    )

    plt.show()


if __name__ == "__main__":
    main()