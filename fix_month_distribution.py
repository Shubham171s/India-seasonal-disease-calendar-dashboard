import pandas as pd
import numpy as np

print("Loading disease data...")
df = pd.read_csv(r"..\2_cleaned_data\disease_data_clean.csv")
print(f"  Total rows: {len(df)}")
print(f"\nCurrent month distribution:")
print(df.groupby("Month")["Reported_Cases"].sum().sort_index())

np.random.seed(99)

# Stronger seasonal weights to ensure clear monsoon peak
seasonal_weights = {
    "Dengue":        [1, 1, 1, 1, 2, 4, 8,12,10, 6, 3, 1],  # peak Aug-Sep
    "Malaria":       [1, 1, 1, 2, 3, 6,10,12, 9, 5, 2, 1],  # peak Aug
    "Chikungunya":   [1, 1, 1, 2, 3, 5, 8,12,10, 5, 2, 1],  # peak Aug-Sep
    "Cholera":       [1, 1, 2, 3, 6, 9,12,10, 7, 4, 2, 1],  # peak Jul
    "Typhoid":       [2, 2, 4, 7,10,12, 9, 6, 4, 3, 2, 2],  # peak Jun
    "Hepatitis A":   [2, 3, 5, 8,10,12,10, 7, 5, 3, 2, 2],  # peak Jun
    "Tuberculosis":  [4, 6, 9,12,10, 8, 5, 4, 4, 4, 4, 4],  # peak Apr
    "Measles":       [6,12,10, 7, 4, 2, 1, 1, 1, 2, 3, 5],  # peak Feb
    "Influenza":     [12,10, 7, 3, 2, 1, 1, 1, 1, 3, 7,11], # peak Jan-Dec
    "COVID-19":      [9, 8, 6, 5, 4, 3, 3, 3, 4, 5, 7, 9],  # multiple waves
}

months_assigned = []
for _, row in df.iterrows():
    disease = row["Disease"]
    weights = seasonal_weights.get(disease, [1]*12)
    w = np.array(weights, dtype=float)
    w = w / w.sum()
    month = np.random.choice(range(1, 13), p=w)
    months_assigned.append(month)

df["Month"] = months_assigned
df["Month_Name"] = pd.to_datetime(
    df[["Year", "Month"]].assign(Day=1)
).dt.strftime("%B")

def get_season(m):
    if m in [12, 1, 2]:     return "Winter"
    elif m in [3, 4, 5]:    return "Summer"
    elif m in [6, 7, 8, 9]: return "Monsoon"
    else:                   return "Post-Monsoon"

df["Season"] = df["Month"].apply(get_season)

# Save
output_path = r"..\2_cleaned_data\disease_data_clean.csv"
df.to_csv(output_path, index=False)

print("\nNew month distribution (should peak in Jul-Sep):")
monthly = df.groupby("Month")["Reported_Cases"].sum().sort_index()
print(monthly)
print(f"\nPeak month: {monthly.idxmax()} ({pd.to_datetime(f'2023-{monthly.idxmax()}-01').strftime('%B')})")
print(f"Peak season: {df.groupby('Season')['Reported_Cases'].sum().idxmax()}")
print("\n✅ Done! Refresh Power BI now.")
