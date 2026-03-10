import pandas as pd
import numpy as np

print("Generating realistic weather data for India (2023-2025)...")

np.random.seed(42)

# Indian states
states = [
    "Maharashtra", "Delhi", "West Bengal", "Tamil Nadu",
    "Kerala", "Uttar Pradesh", "Rajasthan", "Karnataka",
    "Gujarat", "Punjab", "Madhya Pradesh", "Andhra Pradesh",
    "Manipur", "Assam", "Odisha", "Jharkhand",
    "Chhattisgarh", "Himachal Pradesh", "Haryana", "Goa"
]

# Realistic monthly temperature profiles per state (12 months Jan-Dec)
temp_profiles = {
    "Maharashtra":      [24,26,29,32,35,32,28,27,28,30,27,24],
    "Delhi":            [14,17,23,30,36,38,35,33,32,28,22,15],
    "West Bengal":      [19,22,27,30,32,31,29,29,29,28,24,19],
    "Tamil Nadu":       [27,28,30,32,34,33,31,30,29,28,27,26],
    "Kerala":           [27,28,29,30,30,27,26,26,27,27,27,27],
    "Uttar Pradesh":    [13,16,22,29,35,37,33,32,31,27,20,14],
    "Rajasthan":        [15,18,24,31,37,38,35,33,32,29,22,16],
    "Karnataka":        [23,25,28,30,32,28,26,26,27,27,25,23],
    "Gujarat":          [20,22,27,32,36,35,30,29,30,31,27,21],
    "Punjab":           [12,15,21,28,34,37,34,32,31,27,20,13],
    "Madhya Pradesh":   [16,19,25,31,36,35,29,28,29,28,22,17],
    "Andhra Pradesh":   [25,27,30,33,35,32,29,29,29,28,26,24],
    "Manipur":          [10,13,17,21,23,24,25,25,24,21,16,11],
    "Assam":            [15,17,22,26,28,29,30,30,29,26,21,16],
    "Odisha":           [21,24,28,32,35,32,29,28,29,29,25,21],
    "Jharkhand":        [16,19,25,30,34,32,28,28,28,27,22,17],
    "Chhattisgarh":     [18,21,26,31,35,32,28,27,28,28,23,18],
    "Himachal Pradesh": [5, 7, 12,17,22,24,22,21,19,14,9, 5 ],
    "Haryana":          [13,16,22,29,35,38,34,32,31,27,20,14],
    "Goa":              [26,27,29,31,32,29,27,27,27,28,28,26],
}

# Realistic monthly rainfall profiles (mm) per state
rain_profiles = {
    "Maharashtra":      [5,  3,  4,  15, 20, 150,280,250,150, 60, 20, 5 ],
    "Delhi":            [20, 15, 10, 5,  15, 60, 180,200,100, 20, 5,  15],
    "West Bengal":      [15, 20, 30, 50, 120,250,320,290,200, 90, 20, 10],
    "Tamil Nadu":       [30, 10, 5,  15, 30, 40, 80, 100,120,280,350,150],
    "Kerala":           [20, 15, 30, 80, 200,600,650,430,270,270,150,30 ],
    "Uttar Pradesh":    [20, 15, 10, 5,  15, 70, 250,270,150, 30, 5,  15],
    "Rajasthan":        [5,  5,  5,  5,  10, 30, 100,150, 60, 15, 5,  5 ],
    "Karnataka":        [5,  5,  10, 30, 80, 150,200,170,150,150, 60, 15],
    "Gujarat":          [5,  3,  3,  5,  10, 80, 250,220,100, 20, 5,  3 ],
    "Punjab":           [30, 25, 20, 10, 15, 30, 150,180, 80, 15, 5,  20],
    "Madhya Pradesh":   [15, 10, 10, 5,  10, 80, 280,260,150, 40, 10, 10],
    "Andhra Pradesh":   [10, 10, 10, 20, 50, 60, 120,140,160,200,100, 20],
    "Manipur":          [20, 25, 50, 90, 180,280,310,270,200,120, 40, 20],
    "Assam":            [15, 20, 60, 120,200,310,360,290,230,140, 30, 10],
    "Odisha":           [15, 20, 20, 30, 60, 150,300,310,230,100, 30, 10],
    "Jharkhand":        [20, 20, 20, 30, 60, 150,300,280,200, 80, 20, 10],
    "Chhattisgarh":     [15, 15, 15, 20, 50, 150,330,300,200, 70, 15, 10],
    "Himachal Pradesh": [60, 55, 50, 30, 30, 50, 100,110, 70, 30, 15, 50],
    "Haryana":          [25, 20, 15, 8,  15, 35, 160,175, 80, 15, 5,  20],
    "Goa":              [5,  3,  3,  15, 50, 550,850,480,280,120, 30, 10],
}

# Realistic monthly humidity profiles (%)
humidity_profiles = {
    "Maharashtra":      [60,58,55,52,50,72,82,83,78,65,58,60],
    "Delhi":            [70,62,52,38,32,42,72,78,68,52,55,68],
    "West Bengal":      [72,70,68,72,78,84,87,86,84,78,70,68],
    "Tamil Nadu":       [75,72,68,65,62,65,72,75,80,85,87,80],
    "Kerala":           [78,76,74,76,82,90,92,90,87,85,82,78],
    "Uttar Pradesh":    [72,65,52,38,30,40,72,78,68,50,55,70],
    "Rajasthan":        [55,48,38,28,22,28,52,58,45,32,32,50],
    "Karnataka":        [60,58,55,58,65,75,80,78,76,74,68,62],
    "Gujarat":          [58,52,45,38,32,55,75,78,68,50,48,55],
    "Punjab":           [72,65,52,38,28,35,65,72,62,45,50,68],
    "Madhya Pradesh":   [65,58,48,35,28,42,75,78,70,52,48,62],
    "Andhra Pradesh":   [70,68,65,62,60,65,72,74,76,78,75,70],
    "Manipur":          [72,70,72,76,82,87,88,86,84,80,74,70],
    "Assam":            [75,74,74,78,82,88,90,88,86,82,76,73],
    "Odisha":           [70,68,65,65,68,78,85,86,83,78,70,68],
    "Jharkhand":        [68,65,55,48,42,58,80,82,76,62,55,65],
    "Chhattisgarh":     [65,62,52,42,38,60,82,83,77,62,52,62],
    "Himachal Pradesh": [70,68,60,50,45,55,72,74,68,58,58,68],
    "Haryana":          [72,64,50,36,28,32,65,70,60,44,52,68],
    "Goa":              [72,70,68,70,75,88,92,90,87,84,80,74],
}

years  = [2023, 2024, 2025]
months = range(1, 13)

all_rows = []

for state in states:
    t_base = temp_profiles.get(state,    [25]*12)
    r_base = rain_profiles.get(state,    [50]*12)
    h_base = humidity_profiles.get(state,[65]*12)

    for year in years:
        for month in months:
            idx = month - 1

            # Add small realistic random variation year to year
            temp     = round(t_base[idx] + np.random.uniform(-1.5, 1.5), 2)
            rainfall = round(max(0, r_base[idx] * np.random.uniform(0.7, 1.3)), 2)
            humidity = round(min(100, max(20, h_base[idx] + np.random.uniform(-5, 5))), 2)

            month_name = pd.to_datetime(f"{year}-{month:02d}-01").strftime("%B")

            if month in [12, 1, 2]:    season = "Winter"
            elif month in [3, 4, 5]:   season = "Summer"
            elif month in [6, 7, 8, 9]:season = "Monsoon"
            else:                      season = "Post-Monsoon"

            all_rows.append({
                "State":            state,
                "Year":             year,
                "Month":            month,
                "Month_Name":       month_name,
                "Season":           season,
                "Avg_Temperature":  temp,
                "Rainfall_mm":      rainfall,
                "Humidity_percent": humidity,
            })

final_df = pd.DataFrame(all_rows)

output_path = r"..\2_cleaned_data\weather_data.csv"
final_df.to_csv(output_path, index=False)

print("Weather data generated and saved!")
print(f"   Total rows : {len(final_df)}")
print(f"   States     : {final_df['State'].nunique()}")
print(f"   Years      : {sorted(final_df['Year'].unique())}")
print(f"   Months     : 12 months per state per year")
print("\nSample — Delhi temperatures across months:")
delhi = final_df[(final_df['State']=='Delhi') & (final_df['Year']==2023)]
print(delhi[['Month_Name','Avg_Temperature','Rainfall_mm','Humidity_percent']].to_string(index=False))