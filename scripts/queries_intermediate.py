import pandas as pd
import os

CLEAN_PATH = "data/cleaned/"

# Load all cleaned CSVs
athletes_df = pd.read_csv(f"{CLEAN_PATH}athletes_cleaned.csv")
coaches_df = pd.read_csv(f"{CLEAN_PATH}coaches_cleaned.csv")
medal_type_df = pd.read_csv(f"{CLEAN_PATH}medal_type_cleaned.csv")
medals_total_df = pd.read_csv(f"{CLEAN_PATH}medals_total_cleaned.csv")
technical_df = pd.read_csv(f"{CLEAN_PATH}technical_officials_cleaned.csv")

print("✔ All cleaned CSVs loaded for intermediate queries!\n")
print("Athletes shape:", athletes_df.shape)
print("Coaches shape:", coaches_df.shape)
print("Medal_type shape:", medal_type_df.shape)
print("Medals_total shape:", medals_total_df.shape)
print("Technical shape:", technical_df.shape)

# -------------------------------
# INTERMEDIATE QUERIES
# -------------------------------

# 1. Merge athletes with medal_type
if "athlete_id" in athletes_df.columns and "athlete_id" in medal_type_df.columns:
    athletes_medals = pd.merge(athletes_df, medal_type_df, on="athlete_id", how="inner")
    print("\nSample of Athletes with their Medals:")
    print(athletes_medals.head())
else:
    print("\n⚠ athlete_id column mismatch between athletes and medal_type datasets!")

# 2. Medal count per discipline
if "discipline" in athletes_df.columns and "Medal" in medal_type_df.columns:
    medals_by_discipline = athletes_medals.groupby("discipline")["Medal"].count().reset_index(name="medal_count")
    print("\nMedal count per Discipline:")
    print(medals_by_discipline.sort_values("medal_count", ascending=False).head())

# 3. Top 5 athletes by number of medals
if "Medal" in medal_type_df.columns:
    top_athletes_medals = athletes_medals.groupby(["athlete_id", "name"])["Medal"].count().reset_index(name="medal_count")
    print("\nTop 5 Athletes by Medal Count:")
    print(top_athletes_medals.sort_values("medal_count", ascending=False).head())

# 4. Country-wise medal tally
# Detect medal column dynamically
medal_col = None
for col in athletes_medals.columns:
    if "medal" in col.lower():
        medal_col = col
        break

country_col = None
for col in athletes_medals.columns:
    if "country_code" in col.lower() or "country" in col.lower():
        country_col = col
        break

if medal_col and country_col:
    country_medals = athletes_medals.groupby(country_col)[medal_col].count().reset_index(name="medal_count")
    print(f"\nCountry-wise Medal Count (using {country_col} and {medal_col}):")
    print(country_medals.sort_values("medal_count", ascending=False).head())
else:
    print("\n⚠ Medal or country column not found in athletes_medals dataset!")

# 5. Coaches per discipline
if "discipline" in coaches_df.columns:
    coaches_per_discipline = coaches_df.groupby("discipline").size().reset_index(name="coach_count")
    print("\nCoaches per Discipline:")
    print(coaches_per_discipline.sort_values("coach_count", ascending=False).head())

# 6. Athlete-to-Coach Ratio per Country
if "country_code" in athletes_df.columns and "country_code" in coaches_df.columns:
    athletes_per_country = athletes_df.groupby("country_code")["athlete_id"].nunique().reset_index(name="athlete_count")
    coaches_per_country = coaches_df.groupby("country_code").size().reset_index(name="coach_count")
    athlete_coach_ratio = pd.merge(athletes_per_country, coaches_per_country, on="country_code", how="inner")
    athlete_coach_ratio["ratio"] = athlete_coach_ratio["athlete_count"] / athlete_coach_ratio["coach_count"]
    print("\nAthlete-to-Coach Ratio per Country:")
    print(athlete_coach_ratio.head())

# 7. Technical officials distribution by country
if "country_code" in technical_df.columns:
    officials_by_country = technical_df.groupby("country_code").size().reset_index(name="official_count")
    print("\nTechnical Officials per Country:")
    print(officials_by_country.sort_values("official_count", ascending=False).head())

print("\n✔ Intermediate queries executed successfully!")