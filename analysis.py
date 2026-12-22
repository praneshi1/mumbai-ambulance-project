from pathlib import Path
from matplotlib import table
import pandas as pd
def load_data():
    df = pd.read_csv("travel_times.csv")
    return df
def fastest_hospital():
    df=load_data()
    filtered = df[(df["peak_time_min"] <= 15) & (df["midnight_time_min"] <= 15)]
    sorted=filtered.sort_values(by=["peak_time_min","midnight_time_min"], ascending=True)
    return sorted
print(fastest_hospital())
result = fastest_hospital()
reachable_count = result["area_name"].nunique()
total_areas = load_data()["area_name"].nunique()
percent = (reachable_count / total_areas) * 100
print(f"{reachable_count} / {total_areas} areas ({percent:.1f}%) are within 15 min at both peak and midnight.")


    

    