import pandas as pd
import numpy as np

print("Loading disease data...")
df = pd.read_csv(r"C:\Users\sharm\SeasonalDiseaseCalendar\1_raw_data\indian_state_disease_surveillance_100k.csv")
print(f"  Raw rows: {len(df)}")

# ── 1. Fix Date Column ───────────────────────────────────────────────────────
print("\nCleaning dates...")

def parse_date(val):
    try:
        return pd.to_datetime(val, dayfirst=True)
    except:
        return pd.NaT

df["Report_Date_Clean"] = df["Report_Date"].apply(parse_date)

# Drop rows where date could not be parsed
before = len(df)
df = df.dropna(subset=["Report_Date_Clean"])
after = len(df)
print(f"  Removed {before - after} rows with bad dates")
print(f"  Remaining rows: {after}")

# Extract time parts
df["Year"]       = df["Report_Date_Clean"].dt.year
df["Month"]      = df["Report_Date_Clean"].dt.month
df["Month_Name"] = df["Report_Date_Clean"].dt.strftime("%B")

# ── 2. Add Season Column ─────────────────────────────────────────────────────
def get_season(month):
    if month in [12, 1, 2]:
        return "Winter"
    elif month in [3, 4, 5]:
        return "Summer"
    elif month in [6, 7, 8, 9]:
        return "Monsoon"
    else:
        return "Post-Monsoon"

df["Season"] = df["Month"].apply(get_season)

# ── 3. Add Disease Category ──────────────────────────────────────────────────
category_map = {
    "Dengue":        "Vector-borne",
    "Malaria":       "Vector-borne",
    "Chikungunya":   "Vector-borne",
    "Cholera":       "Waterborne",
    "Typhoid":       "Waterborne",
    "Hepatitis A":   "Waterborne",
    "Tuberculosis":  "Airborne",
    "Measles":       "Airborne",
    "Influenza":     "Respiratory",
    "COVID-19":      "Respiratory",
}
df["Disease_Category"] = df["Disease"].map(category_map)

# ── 4. Clean Numeric Columns ─────────────────────────────────────────────────
for col in ["Reported_Cases", "Deaths", "Recovered", "Hospitalizations"]:
    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0).astype(int)

# ── 5. Add Calculated Columns ────────────────────────────────────────────────
df["Fatality_Rate_%"] = (
    df["Deaths"] / df["Reported_Cases"].replace(0, np.nan) * 100
).round(2)

df["Recovery_Rate_%"] = (
    df["Recovered"] / df["Reported_Cases"].replace(0, np.nan) * 100
).round(2)

# ── 6. Standardize Text Columns ─────────────────────────────────────────────
df["State"]   = df["State"].str.strip().str.title()
df["Disease"] = df["Disease"].str.strip()
df["Gender"]  = df["Gender"].str.strip().str.title()

# ── 7. Select and Reorder Final Columns ─────────────────────────────────────
final_df = df[[
    "Record_ID", "Year", "Month", "Month_Name", "Season",
    "State", "District", "Disease", "Disease_Category",
    "Age", "Gender", "Reporting_Facility_Type",
    "Reported_Cases", "Deaths", "Recovered", "Hospitalizations",
    "Fatality_Rate_%", "Recovery_Rate_%"
]]

# ── 8. Save ──────────────────────────────────────────────────────────────────
output_path = r"C:\Users\sharm\SeasonalDiseaseCalendar\2_cleaned_data\disease_data_clean.csv"
final_df.to_csv(output_path, index=False)

print("\n✅ Disease data cleaned and saved!")
print(f"   Total rows       : {len(final_df)}")
print(f"   States           : {final_df['State'].nunique()}")
print(f"   Diseases         : {final_df['Disease'].nunique()}")
print(f"   Years            : {final_df['Year'].min()} to {final_df['Year'].max()}")
print(f"   Disease types    : {final_df['Disease'].unique().tolist()}")
print(f"   Seasons          : {final_df['Season'].value_counts().to_dict()}")
print("\nPreview:")
print(final_df.head(10).to_string(index=False))
