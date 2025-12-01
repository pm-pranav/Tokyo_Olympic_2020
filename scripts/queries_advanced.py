import pandas as pd
import os

CLEAN_PATH = "data/cleaned/"

# Load all cleaned CSVs
athletes_df = pd.read_csv(f"{CLEAN_PATH}athletes_cleaned.csv")
coaches_df = pd.read_csv(f"{CLEAN_PATH}coaches_cleaned.csv")
medal_type_df = pd.read_csv(f"{CLEAN_PATH}medal_type_cleaned.csv")
medals_total_df = pd.read_csv(f"{CLEAN_PATH}medals_total_cleaned.csv")
technical_df = pd.read_csv(f"{CLEAN_PATH}technical_officials_cleaned.csv")

print("✔ All cleaned CSVs loaded for advanced queries!\n")

# -------------------------------
# ADVANCED QUERIES
# -------------------------------

# 1. Top 3 disciplines by medal count per country
athletes_medals = pd.merge(athletes_df, medal_type_df, on="athlete_id", how="inner")

medal_col = [c for c in athletes_medals.columns if "medal" in c.lower()][0]
country_col = [c for c in athletes_medals.columns if "country_code" in c.lower()][0]
discipline_col = [c for c in athletes_medals.columns if "discipline" in c.lower()][0]

discipline_country_medals = (
    athletes_medals.groupby([country_col, discipline_col])[medal_col]
    .count()
    .reset_index(name="medal_count")
)

top_disciplines_per_country = discipline_country_medals.sort_values(
    ["country_code_x", "medal_count"], ascending=[True, False]
).groupby(country_col).head(3)

print("\nTop 3 Disciplines by Medal Count per Country:")
print(top_disciplines_per_country.head(15))

# 2. Athlete ranking within each discipline (like SQL RANK)
# Detect discipline column dynamically
discipline_col = None
for col in athletes_medals.columns:
    if "discipline" in col.lower():
        discipline_col = col
        break

medal_col = None
for col in athletes_medals.columns:
    if "medal" in col.lower():
        medal_col = col
        break

if discipline_col and medal_col:
    athlete_medal_counts = (
        athletes_medals.groupby([discipline_col, "athlete_id", "name"])[medal_col]
        .count()
        .reset_index(name="medal_count")
    )

    athlete_medal_counts["rank_in_discipline"] = athlete_medal_counts.groupby(discipline_col)[
        "medal_count"
    ].rank(method="dense", ascending=False)

    print(f"\nAthlete Ranking within each Discipline (using {discipline_col}):")
    print(athlete_medal_counts.sort_values([discipline_col, "rank_in_discipline"]).head(15))
else:
    print("\n⚠ Discipline or Medal column not found in athletes_medals dataset!")

# 3. Country performance: athlete-to-coach ratio vs medals
athletes_per_country = athletes_df.groupby("country_code")["athlete_id"].nunique().reset_index(name="athlete_count")
coaches_per_country = coaches_df.groupby("country_code").size().reset_index(name="coach_count")
medals_per_country = medal_type_df.groupby("country_code").size().reset_index(name="medal_count")

country_perf = athletes_per_country.merge(coaches_per_country, on="country_code", how="left")
country_perf = country_perf.merge(medals_per_country, on="country_code", how="left")
country_perf["athlete_coach_ratio"] = country_perf["athlete_count"] / country_perf["coach_count"]

print("\nCountry Performance (Athlete-Coach Ratio vs Medal Count):")
print(country_perf.sort_values("medal_count", ascending=False).head(10))

# 4. Discipline medal share per country (percentage contribution)
discipline_share = (
    discipline_country_medals.groupby(country_col)
    .apply(lambda x: x.assign(share=(x["medal_count"] / x["medal_count"].sum()) * 100))
    .reset_index(drop=True)
)

print("\nDiscipline Medal Share per Country (sample):")
print(discipline_share.head(15))

# 5. Officials to athletes ratio per country
if "country_code" in technical_df.columns:
    officials_per_country = technical_df.groupby("country_code").size().reset_index(name="official_count")
    officials_ratio = athletes_per_country.merge(officials_per_country, on="country_code", how="inner")
    officials_ratio["officials_per_100_athletes"] = (officials_ratio["official_count"] / officials_ratio["athlete_count"]) * 100
    print("\nOfficials per 100 Athletes (sample):")
    print(officials_ratio.head())
else:
    print("\n⚠ No country_code column found in technical_officials dataset!")

print("\n✔ Advanced queries executed successfully!")