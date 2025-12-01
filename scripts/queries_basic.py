import pandas as pd
import os

CLEAN_PATH = "data/cleaned/"

# Load all cleaned CSVs
athletes_df = pd.read_csv(f"{CLEAN_PATH}athletes_cleaned.csv")
coaches_df = pd.read_csv(f"{CLEAN_PATH}coaches_cleaned.csv")
medal_type_df = pd.read_csv(f"{CLEAN_PATH}medal_type_cleaned.csv")
medals_total_df = pd.read_csv(f"{CLEAN_PATH}medals_total_cleaned.csv")
technical_df = pd.read_csv(f"{CLEAN_PATH}technical_officials_cleaned.csv")

print("✔ All cleaned CSVs loaded for queries!\n")

# -------------------------------
# BASIC QUERIES
# -------------------------------

# 1. Count total athletes
print("Total Athletes:", athletes_df["athlete_id"].nunique())

# 2. Top 5 countries by total medals
top_countries = medals_total_df.sort_values("Total", ascending=False).head(5)
if "Country_Code" in top_countries.columns:
    print("\nTop 5 Countries by Total Medals:")
    print(top_countries[["Country_Code", "Total"]])
elif "country_code" in top_countries.columns:
    print("\nTop 5 Countries by Total Medals:")
    print(top_countries[["country_code", "Total"]])
else:
    print("\n⚠ No country code column found in medals_total dataset!")
    print(top_countries.head())

# 3. Athletes born after 2000
young_athletes = athletes_df[athletes_df["birth_date"] >= "2000-01-01"]
print("\nSample of Athletes born after 2000:")
print(young_athletes.head())

# 4. Coaches count by country (using country_code column)
if "country_code" in coaches_df.columns:
    coaches_by_country = coaches_df.groupby("country_code").size().reset_index(name="coach_count")
    print("\nCoaches count by Country:")
    print(coaches_by_country.head())
else:
    print("\n⚠ No country_code column found in coaches dataset!")

# 5. Medal distribution by type (Gold/Silver/Bronze)
if "Medal" in medal_type_df.columns:
    medal_distribution = medal_type_df["Medal"].value_counts()
    print("\nMedal Distribution:")
    print(medal_distribution)
else:
    print("\n⚠ Medal column not found in medal_type dataset!")

# 6. Technical officials count
if "official_id" in technical_df.columns:
    print("\nTotal Technical Officials:", technical_df["official_id"].nunique())
else:
    print("\n⚠ official_id column not found in technical_officials dataset!")

print("\n✔ Basic queries executed successfully!")