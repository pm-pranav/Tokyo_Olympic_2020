import pandas as pd
import os

CLEAN_PATH = "data/cleaned/"

def load_athletes():
    df = pd.read_csv(f"{CLEAN_PATH}athletes_cleaned.csv")
    print(f"✔ athletes_cleaned.csv loaded! Shape: {df.shape}")
    return df

def load_coaches():
    df = pd.read_csv(f"{CLEAN_PATH}coaches_cleaned.csv")
    print(f"✔ coaches_cleaned.csv loaded! Shape: {df.shape}")
    return df

def load_medal_type():
    df = pd.read_csv(f"{CLEAN_PATH}medal_type_cleaned.csv")
    print(f"✔ medal_type_cleaned.csv loaded! Shape: {df.shape}")
    return df

def load_medals_total():
    df = pd.read_csv(f"{CLEAN_PATH}medals_total_cleaned.csv")
    print(f"✔ medals_total_cleaned.csv loaded! Shape: {df.shape}")
    return df

def load_technical():
    df = pd.read_csv(f"{CLEAN_PATH}technical_officials_cleaned.csv")
    print(f"✔ technical_officials_cleaned.csv loaded! Shape: {df.shape}")
    return df


if __name__ == "__main__":
    athletes_df = load_athletes()
    coaches_df = load_coaches()
    medal_type_df = load_medal_type()
    medals_total_df = load_medals_total()
    technical_df = load_technical()

    print("\nALL CLEANED FILES LOADED SUCCESSFULLY!")   