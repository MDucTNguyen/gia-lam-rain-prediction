"""Fetch daily weather for Gia Lam and pair each day with the next day's label."""
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

import pandas as pd

CSV = Path(__file__).resolve().with_name("gialam_weather_2023_2025.csv")
FEATURES = ["temperature_2m_mean", "relative_humidity_2m_mean", "surface_pressure_mean",
            "wind_speed_10m_max", "cloud_cover_mean", "precipitation_sum"]
START, END = "2023-01-01", "2025-12-31"


def prepare(daily):
    frame = pd.DataFrame(daily)[["time", *FEATURES]].copy()
    frame["time"] = pd.to_datetime(frame["time"])
    frame = frame.sort_values("time").reset_index(drop=True)
    if not pd.DatetimeIndex(frame.time).equals(pd.date_range(START, END)):
        raise ValueError("Expected one row per calendar day over 2023–2025.")
    if frame.isna().any().any():
        raise ValueError("Missing weather observations. Check the source before labeling.")
    tomorrow = frame.precipitation_sum.shift(-1)
    frame["rain_tomorrow"] = (tomorrow > 1.0).astype(int)
    return frame.loc[tomorrow.notna()].copy()


def load():
    if not CSV.exists():
        query = urlencode(dict(latitude=21.0144, longitude=105.9432, start_date=START,
                               end_date=END, daily=",".join(FEATURES), timezone="Asia/Bangkok"))
        url = "https://archive-api.open-meteo.com/v1/archive?" + query
        print("Downloading daily weather from Open-Meteo…")
        with urlopen(url, timeout=60) as stream:
            daily = json.load(stream)["daily"]
        prepare(daily).to_csv(CSV, index=False)
    data = pd.read_csv(CSV, parse_dates=["time"])[["time", *FEATURES, "rain_tomorrow"]]
    if not pd.DatetimeIndex(data.time).equals(pd.date_range(START, END)[:-1]):
        raise ValueError("Check the dates in the local CSV.")
    if data.isna().any().any() or not data.rain_tomorrow.isin([0, 1]).all():
        raise ValueError("Missing values or invalid labels in the local CSV.")
    return data


if __name__ == "__main__":
    print(load().shape)
