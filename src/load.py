"""Load and align the generation and weather files for one plant."""
import pandas as pd

# Plant 1's generation file uses a different date format from the other three files.
GEN_DATE_FORMAT = {1: "%d-%m-%Y %H:%M", 2: "%Y-%m-%d %H:%M:%S"}
WEATHER_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def load_plant(data_dir, plant):
    gen = pd.read_csv(f"{data_dir}/Plant_{plant}_Generation_Data.csv")
    weather = pd.read_csv(f"{data_dir}/Plant_{plant}_Weather_Sensor_Data.csv")
    gen["DATE_TIME"] = pd.to_datetime(gen["DATE_TIME"], format=GEN_DATE_FORMAT[plant])
    weather["DATE_TIME"] = pd.to_datetime(weather["DATE_TIME"], format=WEATHER_DATE_FORMAT)
    gen = gen.rename(columns={"SOURCE_KEY": "INVERTER"})
    weather = weather.drop(columns=["PLANT_ID", "SOURCE_KEY"])
    return gen, weather


def merge_weather(gen, weather, plant):
    """Attach weather to every generation row, and report how many rows found a match.
    A low match rate means the join is broken (e.g. a date format problem)."""
    merged = gen.merge(weather, on="DATE_TIME", how="left")
    unmatched = int(merged["IRRADIATION"].isna().sum())
    print(f"Plant {plant}: {len(merged) - unmatched:,} of {len(merged):,} generation rows "
          f"matched weather ({unmatched} unmatched)")
    if unmatched > 0.01 * len(merged):
        raise ValueError(f"Plant {plant}: over 1% of rows have no weather - check date parsing")
    return merged


def full_time_index(gen):
    """Every 15-minute timestamp from the first day 00:00 to the last day 23:45."""
    start = gen["DATE_TIME"].min().normalize()
    end = gen["DATE_TIME"].max().normalize() + pd.Timedelta("23:45:00")
    return pd.date_range(start, end, freq="15min")
